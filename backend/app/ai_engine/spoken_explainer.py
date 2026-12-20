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
    display_name = ctx.get("display_name") or "your uploaded report"
    category = ctx.get("report_category") or "Document Report"
    report_date = ctx.get("report_date")
    page_count = int(ctx.get("page_count") or 1)
    pages: List[Dict[str, Any]] = ctx.get("pages") or []
    results: List[Dict[str, Any]] = ctx.get("results") or []
    terms: List[Dict[str, Any]] = ctx.get("terms") or []
    sections: Dict[str, Any] = ctx.get("sections") or {}
    comp: Dict[str, Any] = ctx.get("comprehensive_analysis") or {}
    urgent: List[Dict[str, Any]] = ctx.get("urgent_notices") or []

    combined_text = " ".join((p.get("text") or "") for p in pages)
    extracted_words = len(re.findall(r"\S+", combined_text))
    tables = comp.get("tables_analysis") or []
    numeric_stats = (comp.get("statistical_analysis") or {}).get("numeric_columns") or []
    findings = sections.get("findings") or []
    impressions = sections.get("impressions") or []
    negations = sections.get("negations") or []

    # Check honest sufficiency without artificial repetition
    has_rich_data = (
        len(results) >= 2
        or len(tables) >= 1
        or len(findings) >= 2
        or extracted_words >= 45
    )

    if not has_rich_data and extracted_words < 35 and len(results) == 0:
        note = (
            f"This document contains limited extracted text ({extracted_words} words), "
            "so a full 50-second explanation cannot be generated without adding unsupported information."
        )
        short_paras = [
            f"Hello. You uploaded {display_name}, identified as a {category} across {page_count} page.",
        ]
        if combined_text.strip():
            short_paras.append(f"The readable text extracted from this file states: {combined_text.strip()[:300]}.")
        short_paras.append(
            "Because there is very little text or structured data in the uploaded file, only these verified facts are summarized. Please upload a clearer or more complete report if more detail is needed."
        )
        return [_clean_sentence(p) for p in short_paras], True, note

    paragraphs: List[str] = []

    # 1. Warm Introduction & Overview
    date_phrase = f", dated {report_date}," if report_date else ""
    page_word = "page" if page_count == 1 else "pages"
    paragraphs.append(
        f"Hello, here is a simple explanation of {display_name}, a {category}{date_phrase} covering {page_count} {page_word}."
    )

    # 2. Medical Lab Results Walkthrough
    if results:
        within = [r for r in results if r.get("status_label") == "GREEN"]
        critical = [r for r in results if r.get("status_label") == "RED"]
        flagged = [r for r in results if r.get("status_label") == "AMBER"]
        review_items = [r for r in results if r.get("status_label") in ("GREY", "BLUE")]

        overview_sentence = f"Overall, {len(results)} test measurements were found."
        if within:
            sample_ok = ", ".join(r["test_name"] for r in within[:2])
            overview_sentence += (
                f" Out of these, {len(within)} {'is' if len(within) == 1 else 'are'} within the normal reference range, including {sample_ok}."
            )
        paragraphs.append(overview_sentence)

        if urgent:
            paragraphs.append(
                f"An important notice in the report states: {urgent[0]['text']}. Please inform your doctor promptly."
            )

        # Explain top 2 critical/out-of-range values with clear meaning (~60-88s target across all 10 languages)
        noteworthy = critical + flagged
        if noteworthy:
            for r in noteworthy[:2]:
                unit_spoken = _humanize_unit_for_speech(r.get("unit"))
                val_part = f"{r['value_raw']} {unit_spoken}".strip()
                entry = find_term_entry(r.get("normalized_name") or r["test_name"])
                meaning = ""
                if entry and entry.get("en", {}).get("meaning"):
                    m_txt = entry["en"]["meaning"].strip().rstrip(".")
                    meaning = f" In simple words, it reflects {m_txt[0].lower() + m_txt[1:]}."
                ref_part = f" of {r['ref_range_raw']}" if r.get("ref_range_raw") else ""
                if r.get("status_label") == "RED":
                    desc = f"{r['test_name']} is {val_part}, marked critical compared to the reference range{ref_part}.{meaning}"
                else:
                    dir_word = "above" if r.get("direction") == "above" else "below"
                    desc = f"{r['test_name']} is {val_part}, which is {dir_word} the expected range{ref_part}.{meaning}"
                paragraphs.append(desc)
            if len(noteworthy) > 2:
                extra = ", ".join(f"{x['test_name']} at {x['value_raw']}" for x in noteworthy[2:5])
                paragraphs.append(f"Additional out-of-range findings include {extra}.")
        elif review_items and not within:
            for r in review_items[:2]:
                unit_spoken = _humanize_unit_for_speech(r.get("unit"))
                paragraphs.append(
                    f"{r['test_name']} was recorded as {r['value_raw']} {unit_spoken} without a printed reference range."
                )

        # Include up to 2 within-range explanations when few abnormal exist so duration comfortably exceeds 50s
        if len(noteworthy) <= 1 and len(within) >= 2:
            for r in within[:2]:
                entry = find_term_entry(r.get("normalized_name") or r["test_name"])
                if entry and entry.get("en", {}).get("meaning"):
                    unit_spoken = _humanize_unit_for_speech(r.get("unit"))
                    m_txt = entry["en"]["meaning"].strip().rstrip(".")
                    paragraphs.append(
                        f"Your {r['test_name']} level is {r['value_raw']} {unit_spoken}, within normal limits, reflecting {m_txt[0].lower() + m_txt[1:]}."
                    )

    # 3. Radiology / Narrative Findings & Preserved Negations
    if findings:
        joined_findings = " ".join(f["text"] for f in findings[:2])
        paragraphs.append(f"Regarding written clinical observations, the report notes: {joined_findings}")

    if negations:
        neg_lines = "; ".join(n["phrase"] for n in negations[:2])
        paragraphs.append(
            f"The report also records reassuring negative findings, stating: {neg_lines}."
        )

    if impressions:
        imp_text = " ".join(i["text"] for i in impressions[:2])
        paragraphs.append(f"In the conclusion section, the specialist wrote: {imp_text}")

    # 4. General Tabular / Non-Medical Document Observations
    if not results and (numeric_stats or tables or comp.get("important_insights")):
        if numeric_stats:
            stats_parts = []
            for ns in numeric_stats[:3]:
                stats_parts.append(
                    f"for {ns['column']}, the total is {ns['sum']} with an average of {ns['mean']} across {ns['count']} entries"
                )
            paragraphs.append("From the structured data in this file, " + "; and ".join(stats_parts) + ".")
        insights = comp.get("important_insights") or []
        for ins in insights[:2]:
            paragraphs.append(ins)
        if comp.get("final_conclusion"):
            paragraphs.append(comp["final_conclusion"])

    # Fallback narrative coverage if report is pure prose
    if not results and not findings and not numeric_stats and extracted_words >= 45:
        clean_prose = " ".join(combined_text.split())
        sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", clean_prose) if len(s.strip()) > 15]
        if sentences:
            paragraphs.append("Here are the main points extracted from the document: " + " ".join(sentences[:4]))
        if terms:
            term_notes = [f"{te['term']} means {te['simple_meaning']}" for te in terms[:2]]
            paragraphs.append("Key medical terms mentioned include: " + " ".join(term_notes))

    # 5. Final Summary & Safe Healthcare Reminder
    is_medical = bool(
        results
        or terms
        or findings
        or impressions
        or urgent
        or re.search(
            r"blood|thyroid|liver|kidney|lipid|urine|ultrasound|mri|ct scan|x-ray|discharge|laboratory|haemoglobin|glucose",
            category,
            re.I,
        )
    )
    if is_medical:
        paragraphs.append(
            "In summary, this explanation is for educational understanding only and is not a medical diagnosis. Please review these results with a qualified healthcare professional to discuss any follow-up."
        )
    else:
        paragraphs.append(
            "This completes the audio summary based strictly on the contents extracted from your uploaded file."
        )

    cleaned = [_clean_sentence(p) for p in paragraphs if p.strip()]
    joined_words = len(" ".join(cleaned).split())

    insufficient = False
    note = None
    if joined_words < 95 and extracted_words < 40 and len(results) < 2:
        insufficient = True
        note = (
            "The uploaded document contains limited extractable details, so the spoken summary is kept brief and factual without adding unsupported filler."
        )

    return cleaned, insufficient, note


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
