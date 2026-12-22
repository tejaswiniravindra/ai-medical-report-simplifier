import hashlib
import json
import re
from typing import Any, Dict, List, Optional, Tuple
import requests

from backend.app.ai_engine.spoken_explainer import AUDIO_LANG_LABELS, SUPPORTED_AUDIO_LANGS
from backend.app.translation.translator import protect_clinical_tokens, restore_clinical_tokens

_MEM_CACHE: Dict[Tuple[str, str], Dict[str, Any]] = {}

# Unique sentinel separator unlikely to be modified by translation engines
_SEP = "\n[[[AMRS_SEG]]]\n"
_SEP_RE = re.compile(r"\s*\[\[\[\s*AMRS[_\s]*SEG\s*\]\]\]\s*", re.I)


def _translate_batch_lines(lines: List[str], target_lang: str) -> Tuple[List[str], str]:
    """
    Translate a list of strings in minimal HTTP requests while strictly preserving
    exact numbers, decimal values, and measurement units.
    """
    if target_lang == "en" or not lines:
        return lines, "native_en"

    indexed: List[Tuple[int, str]] = [(i, (s or "").strip()) for i, s in enumerate(lines) if (s or "").strip()]
    if not indexed:
        return lines, "empty"

    # Chunk so each request stays well under URL length limits
    out_map: Dict[int, str] = {}
    used_engine = "unknown"
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
        )
    }

    chunks: List[List[Tuple[int, str]]] = []
    cur: List[Tuple[int, str]] = []
    cur_len = 0
    for item in indexed:
        add_len = len(item[1]) + len(_SEP)
        if cur and cur_len + add_len > 2200:
            chunks.append(cur)
            cur = [item]
            cur_len = len(item[1])
        else:
            cur.append(item)
            cur_len += add_len
    if cur:
        chunks.append(cur)

    for chunk in chunks:
        joined_src = _SEP.join(text for _, text in chunk)
        protected, tokens = protect_clinical_tokens(joined_src)
        translated_joined: Optional[str] = None

        # 1. Google clients5 endpoint (fast, accurate for all 9 Indic languages)
        for client_name, url, extra in [
            ("clients5", "https://clients5.google.com/translate_a/t", {"client": "dict-chrome-ex"}),
            ("gtx", "https://translate.googleapis.com/translate_a/single", {"client": "gtx", "dt": "t"}),
        ]:
            try:
                resp = requests.get(
                    url,
                    params={"sl": "en", "tl": target_lang, "q": protected, **extra},
                    headers=headers,
                    timeout=12,
                )
                if resp.status_code == 200:
                    data = resp.json()
                    cand = ""
                    if client_name == "clients5" and isinstance(data, list):
                        parts: List[str] = []
                        for item in data:
                            if isinstance(item, str):
                                parts.append(item)
                            elif isinstance(item, list) and item and isinstance(item[0], str):
                                parts.append(item[0])
                        cand = " ".join(parts).strip()
                    elif isinstance(data, list) and data:
                        cand = "".join(seg[0] for seg in (data[0] or []) if seg and seg[0]).strip()
                    if cand:
                        translated_joined = restore_clinical_tokens(cand, tokens)
                        used_engine = client_name
                        break
            except Exception:
                continue

        # 2. Fallback: deep_translator GoogleTranslator per line (slower but reliable)
        if translated_joined is None:
            try:
                from deep_translator import GoogleTranslator

                tr = GoogleTranslator(source="en", target=target_lang)
                for idx, orig in chunk:
                    p_one, t_one = protect_clinical_tokens(orig)
                    res_one = tr.translate(p_one)
                    out_map[idx] = restore_clinical_tokens(res_one, t_one) if res_one else orig
                used_engine = "google_translator"
                continue
            except Exception:
                for idx, orig in chunk:
                    out_map[idx] = orig
                continue

        split_parts = _SEP_RE.split(translated_joined)
        if len(split_parts) == len(chunk):
            for (idx, _), part in zip(chunk, split_parts):
                out_map[idx] = part.strip()
        else:
            # If the separator was altered in one chunk, translate items individually for exact alignment
            for idx, orig in chunk:
                p_one, t_one = protect_clinical_tokens(orig)
                try:
                    r_one = requests.get(
                        "https://translate.googleapis.com/translate_a/single",
                        params={"client": "gtx", "sl": "en", "tl": target_lang, "dt": "t", "q": p_one},
                        headers=headers,
                        timeout=8,
                    )
                    if r_one.status_code == 200:
                        d_one = r_one.json()
                        txt_one = "".join(seg[0] for seg in (d_one[0] or []) if seg and seg[0]).strip()
                        out_map[idx] = restore_clinical_tokens(txt_one, t_one) if txt_one else orig
                    else:
                        out_map[idx] = orig
                except Exception:
                    out_map[idx] = orig

    result = [out_map.get(i, lines[i]) for i in range(len(lines))]
    return result, used_engine


def translate_full_medical_report(
    medical_analysis: Dict[str, Any],
    lab_results: List[Dict[str, Any]],
    terms: List[Dict[str, Any]],
    urgent_notices: List[Dict[str, Any]],
    target_lang: str,
) -> Dict[str, Any]:
    """
    Translate the complete medical analysis report (headings are localized in frontend)
    into the target language while keeping all numeric values, units, and classifications exact.
    """
    lang = (target_lang or "en").lower().strip()
    if lang not in SUPPORTED_AUDIO_LANGS:
        raise ValueError(f"Unsupported language '{lang}'. Supported: {', '.join(SUPPORTED_AUDIO_LANGS)}.")

    if lang == "en":
        return {
            "lang": "en",
            "language_name": "English",
            "engine": "native_en",
            "cached": True,
            "medical_analysis": medical_analysis,
            "results_explanations": {str(r["id"]): r.get("explanation") or "" for r in lab_results},
            "terms_explanations": {str(t["id"]): t.get("simple_meaning") or "" for t in terms},
            "urgent_notices": [u.get("text") or "" for u in urgent_notices],
        }

    # Build deterministic content fingerprint for safe in-memory caching
    fingerprint_src = json.dumps(
        {
            "m": medical_analysis,
            "r": [(r.get("id"), r.get("explanation")) for r in lab_results],
            "t": [(t.get("id"), t.get("simple_meaning")) for t in terms],
            "u": [u.get("text") for u in urgent_notices],
        },
        sort_keys=True,
        ensure_ascii=False,
    )
    cache_key = (hashlib.sha256(fingerprint_src.encode("utf-8")).hexdigest()[:24], lang)
    if cache_key in _MEM_CACHE:
        hit = dict(_MEM_CACHE[cache_key])
        hit["cached"] = True
        return hit

    # Collect all dynamic text slots in a fixed order
    slots: List[str] = []

    def add_slot(text: str) -> int:
        idx = len(slots)
        slots.append(text or "")
        return idx

    i_overall = add_slot(medical_analysis.get("overall_health_assessment", ""))
    i_doctor = add_slot(medical_analysis.get("doctor_consultation_advice", ""))
    i_disclaimer = add_slot(medical_analysis.get("disclaimer", ""))

    i_norm = [add_slot(x) for x in (medical_analysis.get("normal_findings") or [])]
    i_abn = [add_slot(x) for x in (medical_analysis.get("abnormal_findings") or [])]
    i_concerns = [add_slot(x) for x in (medical_analysis.get("medical_concerns") or [])]
    i_recs = [add_slot(x) for x in (medical_analysis.get("recommendations") or [])]

    vitals_in = medical_analysis.get("vitals") or []
    i_vitals = [
        {
            "name": add_slot(v.get("name", "")),
            "direction": add_slot(v.get("direction", "")),
            "explanation": add_slot(v.get("explanation", "")),
        }
        for v in vitals_in
    ]

    i_results = {str(r["id"]): add_slot(r.get("explanation") or "") for r in lab_results}
    i_terms = {str(t["id"]): add_slot(t.get("simple_meaning") or "") for t in terms[:12]}
    i_urgent = [add_slot(u.get("text") or "") for u in urgent_notices]

    translated_slots, engine = _translate_batch_lines(slots, lang)

    translated_vitals = []
    for v_orig, v_idx in zip(vitals_in, i_vitals):
        # Strictly preserve numeric value, unit, and NORMAL/ABNORMAL classification
        translated_vitals.append(
            {
                "name": translated_slots[v_idx["name"]],
                "value": v_orig.get("value", ""),
                "unit": v_orig.get("unit", ""),
                "status": v_orig.get("status", "NORMAL"),
                "direction": translated_slots[v_idx["direction"]],
                "explanation": translated_slots[v_idx["explanation"]],
            }
        )

    translated_med = {
        "has_sufficient_medical_data": medical_analysis.get("has_sufficient_medical_data", True),
        "mode": medical_analysis.get("mode", "translated"),
        "mode_label": medical_analysis.get("mode_label", ""),
        "overall_health_assessment": translated_slots[i_overall],
        "normal_findings": [translated_slots[i] for i in i_norm],
        "abnormal_findings": [translated_slots[i] for i in i_abn],
        "medical_concerns": [translated_slots[i] for i in i_concerns],
        "recommendations": [translated_slots[i] for i in i_recs],
        "doctor_consultation_advice": translated_slots[i_doctor],
        "vitals": translated_vitals,
        "disclaimer": translated_slots[i_disclaimer],
    }

    payload = {
        "lang": lang,
        "language_name": AUDIO_LANG_LABELS.get(lang, lang),
        "engine": engine,
        "cached": False,
        "medical_analysis": translated_med,
        "results_explanations": {rid: translated_slots[idx] for rid, idx in i_results.items()},
        "terms_explanations": {tid: translated_slots[idx] for tid, idx in i_terms.items()},
        "urgent_notices": [translated_slots[idx] for idx in i_urgent],
    }
    if engine != "unknown":
        _MEM_CACHE[cache_key] = payload
    return payload

