import hashlib
import re
import time
from typing import Dict, Any, List, Optional, Tuple
import requests

_TRANSLATION_CACHE: Dict[Tuple[str, str], Tuple[str, str]] = {}

from backend.app.ai_engine.comprehensive_analyzer import get_ai_provider_status
from backend.app.config import Config
from backend.app.medical_dictionary.service import find_term_entry
from backend.app.translation.translator import protect_clinical_tokens, restore_clinical_tokens

SUPPORTED_AUDIO_LANGS = ("en", "kn", "hi", "te", "ta", "ml", "mr", "bn", "gu", "pa")

AUDIO_LANG_LABELS = {
    "en": "English",
    "kn": "Kannada",
    "hi": "Hindi",
    "te": "Telugu",
    "ta": "Tamil",
    "ml": "Malayalam",
    "mr": "Marathi",
    "bn": "Bengali",
    "gu": "Gujarati",
    "pa": "Punjabi",
}

MYMEMORY_LOCALE = {
    "kn": "kn-IN",
    "hi": "hi-IN",
    "te": "te-IN",
    "ta": "ta-IN",
    "ml": "ml-IN",
    "mr": "mr-IN",
    "bn": "bn-IN",
    "gu": "gu-IN",
    "pa": "pa-IN",
}


def _clean_sentence(text: str) -> str:
    s = " ".join((text or "").split()).strip()
    if s and s[-1] not in ".!?।":
        s += "."
    return s


def _humanize_unit_for_speech(unit: Optional[str]) -> str:
    if not unit:
        return ""
    u = unit.strip()
    repl = {
        "g/dL": "grams per decilitre",
        "mg/dL": "milligrams per decilitre",
        "mIU/mL": "milli-international units per millilitre",
        "uIU/mL": "micro-international units per millilitre",
        "/cumm": "cells per cubic millimetre",
        "mill/cumm": "million cells per cubic millimetre",
        "U/L": "units per litre",
        "IU/L": "international units per litre",
        "fL": "femtolitres",
        "pg": "picograms",
        "%": "percent",
        "ng/mL": "nanograms per millilitre",
        "pg/mL": "picograms per millilitre",
        "mm/hr": "millimetres per hour",
        "mEq/L": "milliequivalents per litre",
    }
    for k, v in repl.items():
        if u.lower() == k.lower():
            return v
    return u


def _build_english_spoken_paragraphs(ctx: Dict[str, Any]) -> Tuple[List[str], bool, Optional[str]]:
    """
    Build natural, educational spoken paragraphs grounded strictly in the uploaded report.
    Targets ~145–210 words (~55–85 seconds at comfortable neural pace) when sufficient data exists.
    Never fabricates or pads repetitive text if the document has sparse content.
    """
    # Use medical-only analysis strictly — never speak filename, report date, patient/doctor details, or raw OCR text
    from backend.app.ai_engine.medical_analyzer import build_medical_only_analysis

    pages: List[Dict[str, Any]] = ctx.get("pages") or []
    results: List[Dict[str, Any]] = ctx.get("results") or []
    sections: Dict[str, Any] = ctx.get("sections") or {}
    combined_text = " ".join((p.get("text") or "") for p in pages)
    med = build_medical_only_analysis(
        lab_results=results,
        sections=sections,
        combined_text=combined_text,
        settings=None,
        use_ai=False,
    )

    if not med.get("has_sufficient_medical_data"):
        note = (
            "The uploaded report does not contain enough readable medical findings, lab values, or vital signs "
            "to generate a full 50-second medical explanation without inventing information."
        )
        return [
            _clean_sentence(med["overall_health_assessment"]),
            _clean_sentence(med["doctor_consultation_advice"]),
        ], True, note

    paragraphs: List[str] = []
    paragraphs.append("Hello. Here is a simple medical analysis of your findings.")
    paragraphs.append(med["overall_health_assessment"])

    abn = med.get("abnormal_findings") or []
    norm = med.get("normal_findings") or []
    concerns = med.get("medical_concerns") or []
    recs = med.get("recommendations") or []

    if abn:
        paragraphs.append("First, regarding abnormal findings that need attention: " + " ".join(_clean_sentence(x) for x in abn[:4]))
    if norm:
        paragraphs.append("For normal findings within the expected range: " + " ".join(_clean_sentence(x) for x in norm[:3]))
    if concerns:
        paragraphs.append("Possible health concerns to keep in mind: " + " ".join(_clean_sentence(x) for x in concerns[:3]))
    if recs:
        paragraphs.append("Recommended next steps: " + " ".join(_clean_sentence(x) for x in recs[:3]))
    if med.get("doctor_consultation_advice"):
        paragraphs.append(med["doctor_consultation_advice"])

    paragraphs.append(
        "Please remember this explanation is for educational understanding only and is not a medical diagnosis."
    )
    cleaned_paras = [_clean_sentence(p) for p in paragraphs if p and p.strip()]
    word_total = sum(len(p.split()) for p in cleaned_paras)
    is_short = word_total < 80
    note = (
        "This medical report has limited findings, so the explanation covers only the verified medical points without inventing extra details."
        if is_short
        else None
    )
    return cleaned_paras, is_short, note


def _translate_via_ai(english_script: str, target_lang: str, settings: Dict[str, Any]) -> Optional[str]:
    if not (Config.GEMINI_API_KEY or Config.OPENAI_API_KEY):
        # Quick 0.2s port probe before trying Ollama so we never stall 2s on localhost DNS
        import socket

        try:
            with socket.create_connection(("127.0.0.1", 11434), timeout=0.2):
                pass
        except OSError:
            return None

    ai_info = get_ai_provider_status(settings)
    provider = ai_info.get("active_provider")
    if not provider:
        return None
    lang_name = AUDIO_LANG_LABELS[target_lang]
    prompt = (
        f"Translate the following spoken medical/document explanation into natural, clear, conversational {lang_name}. "
        "CRITICAL RULES: Keep all numbers, decimals, dates, and measurement units exact. Do NOT add new findings or diagnoses. "
        "Return ONLY valid JSON: {\"translated_script\": string}.\n\n"
        f"TEXT:\n{english_script}"
    )
    try:
        from backend.app.ai_engine.comprehensive_analyzer import _call_ai_json

        res = _call_ai_json(prompt, provider)
        if res and isinstance(res.get("translated_script"), str) and len(res["translated_script"].strip()) > 20:
            return res["translated_script"].strip()
    except Exception:
        pass
    return None


def _translate_paragraphs(paragraphs: List[str], target_lang: str, settings: Dict[str, Any]) -> Tuple[Optional[str], str]:
    """
    Translate spoken paragraphs into kn, hi, or te while strictly preserving exact numeric values.
    Uses AI provider -> fast single-request GTX endpoint -> parallel MyMemoryTranslator -> GoogleTranslator.
    """
    full_en = " ".join(paragraphs)
    if target_lang == "en":
        return full_en, "native_en"

    cache_key = (hashlib.sha256(full_en.encode("utf-8")).hexdigest()[:24], target_lang)
    if cache_key in _TRANSLATION_CACHE:
        return _TRANSLATION_CACHE[cache_key]

    # 1. Try AI provider if configured
    ai_tr = _translate_via_ai(full_en, target_lang, settings)
    if ai_tr:
        _TRANSLATION_CACHE[cache_key] = (ai_tr, "ai_provider")
        return ai_tr, "ai_provider"

    last_err = ""
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
        )
    }

    # 2. Fast single-shot translate endpoints (clients5 -> gtx fallback)
    for client_name, url, extra in [
        ("clients5", "https://clients5.google.com/translate_a/t", {"client": "dict-chrome-ex"}),
        ("gtx_fast", "https://translate.googleapis.com/translate_a/single", {"client": "gtx", "dt": "t"}),
    ]:
        try:
            protected, tokens = protect_clinical_tokens(full_en)
            params = {"sl": "en", "tl": target_lang, "q": protected, **extra}
            resp = requests.get(url, params=params, headers=headers, timeout=10)
            if resp.status_code == 200:
                data = resp.json()
                joined = ""
                if client_name == "clients5" and isinstance(data, list):
                    parts_c5: List[str] = []
                    for item in data:
                        if isinstance(item, str):
                            parts_c5.append(item)
                        elif isinstance(item, list) and item and isinstance(item[0], str):
                            parts_c5.append(item[0])
                    joined = " ".join(parts_c5).strip()
                elif isinstance(data, list) and data:
                    segs = [item[0] for item in (data[0] or []) if item and item[0]]
                    joined = "".join(segs).strip()
                if joined:
                    out_txt = restore_clinical_tokens(joined, tokens)
                    _TRANSLATION_CACHE[cache_key] = (out_txt, client_name)
                    return out_txt, client_name
            last_err = f"{last_err}; {client_name} status {resp.status_code}".strip("; ")
        except Exception as exc:
            last_err = f"{last_err}; {client_name}: {exc}".strip("; ")

    # 3. Sequential MyMemoryTranslator across <=420 char chunks (avoids 4-thread burst 429s)
    batches: List[str] = []
    buf = ""
    for para in paragraphs:
        if len(buf) + len(para) + 1 <= 420:
            buf = f"{buf} {para}".strip()
        else:
            if buf:
                batches.append(buf)
            if len(para) > 420:
                sents = re.split(r"(?<=[.!?])\s+", para)
                s_buf = ""
                for s in sents:
                    if len(s_buf) + len(s) + 1 <= 420:
                        s_buf = f"{s_buf} {s}".strip()
                    else:
                        if s_buf:
                            batches.append(s_buf)
                        s_buf = s[:420]
                if s_buf:
                    batches.append(s_buf)
                buf = ""
            else:
                buf = para
    if buf:
        batches.append(buf)

    mm_locale = MYMEMORY_LOCALE[target_lang]
    try:
        from deep_translator import MyMemoryTranslator

        mm_parts: List[str] = []
        mm_trans = MyMemoryTranslator(source="en-IN", target=mm_locale)
        for idx, chunk in enumerate(batches):
            if idx > 0:
                time.sleep(0.35)
            prot, toks = protect_clinical_tokens(chunk)
            out = mm_trans.translate(prot)
            if not out or "MYMEMORY WARNING" in out.upper():
                raise RuntimeError(out or "Empty MyMemory response")
            mm_parts.append(restore_clinical_tokens(out, toks))
        out_txt = " ".join(mm_parts)
        _TRANSLATION_CACHE[cache_key] = (out_txt, "mymemory")
        return out_txt, "mymemory"
    except Exception as exc:
        last_err = f"{last_err}; MyMemory: {exc}".strip("; ")

    # 4. Single-request GoogleTranslator fallback (avoid per-chunk 429 bursts)
    try:
        from deep_translator import GoogleTranslator

        time.sleep(1.0)
        g_trans = GoogleTranslator(source="en", target=target_lang)
        protected, tokens = protect_clinical_tokens(full_en[:4500])
        out = g_trans.translate(protected)
        if not out:
            raise RuntimeError("Empty GoogleTranslator response")
        out_txt = restore_clinical_tokens(out, tokens)
        _TRANSLATION_CACHE[cache_key] = (out_txt, "google_translator")
        return out_txt, "google_translator"
    except Exception as exc2:
        last_err = f"{last_err}; GoogleTranslator: {exc2}".strip("; ")

    return None, last_err


def generate_spoken_explanation_payload(
    report_ctx: Dict[str, Any],
    audio_lang: str = "en",
    settings: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Generate the report-grounded spoken script in any of the 10 supported audio languages.
    Never modifies the written English report stored in DB.
    """
    if audio_lang not in SUPPORTED_AUDIO_LANGS:
        raise ValueError(
            "Audio language must be one of: " + ", ".join(SUPPORTED_AUDIO_LANGS) + "."
        )

    settings = settings or {}
    paragraphs_en, insufficient, insufficiency_note = _build_english_spoken_paragraphs(report_ctx)
    script_en = " ".join(paragraphs_en)

    if audio_lang == "en":
        word_count = len(script_en.split())
        # At ~0.94x natural Indian English Edge-TTS speed (~142 words/min), estimate seconds
        est_sec = round((word_count / 140.0) * 60.0, 1)
        return {
            "success": True,
            "audio_lang": "en",
            "spoken_text": script_en,
            "spoken_text_en": script_en,
            "word_count": word_count,
            "estimated_seconds": est_sec,
            "insufficient_for_50s": insufficient,
            "insufficiency_note": insufficiency_note,
            "translation_engine": "native_en",
        }

    translated_text, engine_info = _translate_paragraphs(paragraphs_en, audio_lang, settings)
    if not translated_text:
        return {
            "success": False,
            "audio_lang": audio_lang,
            "spoken_text": "",
            "spoken_text_en": script_en,
            "word_count": len(script_en.split()),
            "estimated_seconds": 0.0,
            "insufficient_for_50s": insufficient,
            "insufficiency_note": insufficiency_note,
            "error": (
                f"Could not translate spoken explanation into {AUDIO_LANG_LABELS[audio_lang]} right now ({engine_info}). Please retry."
            ),
        }

    word_count_en = len(script_en.split())
    est_sec = round((word_count_en / 132.0) * 60.0, 1)
    return {
        "success": True,
        "audio_lang": audio_lang,
        "spoken_text": translated_text,
        "spoken_text_en": script_en,
        "word_count": len(translated_text.split()),
        "estimated_seconds": est_sec,
        "insufficient_for_50s": insufficient,
        "insufficiency_note": insufficiency_note,
        "translation_engine": engine_info,
    }
