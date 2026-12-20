import json
import re
from typing import Dict, Any, List, Optional
import requests

from backend.app.config import Config
from backend.app.utils.privacy import neutralize_prompt_injection, EDUCATIONAL_DISCLAIMER
from backend.app.medical_dictionary.service import find_term_entry


def check_ollama_status(base_url: str = Config.OLLAMA_BASE_URL, model: str = Config.OLLAMA_MODEL) -> Dict[str, Any]:
    try:
        resp = requests.get(f"{base_url.rstrip('/')}/api/tags", timeout=1.5)
        if resp.status_code == 200:
            data = resp.json()
            models = [m.get("name", "") for m in data.get("models", [])]
            has_model = any(model in m for m in models)
            return {"available": True, "models": models, "configured_model_ready": has_model}
    except Exception:
        pass
    return {"available": False, "models": [], "configured_model_ready": False}


def build_rule_based_summary(
    report_category: str,
    lab_results: List[Dict[str, Any]],
    term_explanations: List[Dict[str, Any]],
    sections: Dict[str, Any],
    warnings: List[str],
) -> Dict[str, Any]:
    """
    Deterministic, source-grounded educational explanation engine.
    Never invents numbers, ranges, diagnoses, or prescriptions.
    """
    total = len(lab_results)
    within = [r for r in lab_results if r["status_label"] == "GREEN"]
    above = [r for r in lab_results if r["direction"] == "above"]
    below = [r for r in lab_results if r["direction"] == "below"]
    critical = [r for r in lab_results if r["status_label"] == "RED"]
    verify = [r for r in lab_results if r.get("needs_verification")]

    overview_parts = [
        f"This document appears to be a {report_category}.",
    ]
    if total > 0:
        overview_parts.append(
            f"A total of {total} structured test parameters were identified: "
            f"{len(within)} within the report's printed reference range, "
            f"{len(above)} above the printed range, {len(below)} below the printed range"
            + (f", and {len(critical)} explicitly marked critical by the laboratory." if critical else ".")
        )
    else:
        overview_parts.append(
            "This report primarily contains narrative clinical or radiology observations rather than numerical lab tables."
        )

    if verify:
        overview_parts.append(
            f"{len(verify)} extracted result(s) had lower OCR confidence and are highlighted for your verification against the original image."
        )

    # Explain out-of-range results without diagnosing
    key_findings: List[str] = []
    for r in critical:
        key_findings.append(
            f"[Critical Flag - Page {r['page_number']}] {r['test_name']} is reported as "
            f"{r['value_raw']} {r['unit'] or ''} (printed range: {r['ref_range_raw'] or 'not printed'}). "
            f"Because the laboratory marked this critical, please share it with a doctor promptly."
        )

    for r in above + below:
        entry = find_term_entry(r["normalized_name"])
        meaning = entry["en"]["meaning"] if entry else "a measured laboratory parameter."
        key_findings.append(
            f"[Page {r['page_number']}] {r['test_name']} is {r['value_raw']} {r['unit'] or ''}, "
            f"which is {r['direction']} the printed range ({r['ref_range_raw'] or 'not specified'}). "
            f"In simple terms, {r['normalized_name']} is {meaning[0].lower() + meaning[1:]}"
        )

    # Narrative findings & preserved negations (crucial for MRI/USG/X-ray)
    for f in sections.get("findings", [])[:8]:
        key_findings.append(f"[Finding - Page {f['page']}] {f['text']}")

    # Conclusion explanation
    impressions = sections.get("impressions", [])
    if impressions:
        imp_texts = " ".join(imp["text"] for imp in impressions)
        conclusion_explanation = (
            f"The report's conclusion / impression states: \"{imp_texts}\". "
            "This summary reflects what the reporting clinician or radiologist observed on the study."
        )
    else:
        if total > 0 and not (above or below or critical):
            conclusion_explanation = (
                "All extracted numerical values with printed reference ranges fall within those reported limits. "
                "Please review the full original pages and discuss them with your healthcare provider."
            )
        elif total > 0:
            conclusion_explanation = (
                "Some measured values fall outside the reference intervals printed on the report. "
                "Reference ranges represent typical intervals for a lab method and must be interpreted by your doctor alongside your symptoms and history."
            )
        else:
            conclusion_explanation = (
                "No separate 'Impression' heading was detected; please review the highlighted findings and terminology explanations with your clinician."
            )

    # Preserved negations & uncertainties
    preserved_negations = [
        f"Page {n['page']}: \"{n['line']}\" (negative/absent finding preserved accurately)"
        for n in sections.get("negations", [])[:8]
    ]
    preserved_uncertainties = [
        f"Page {u['page']}: \"{u['line']}\" (clinician uncertainty preserved)"
        for u in sections.get("uncertainties", [])[:6]
    ]

    # Questions for the clinician
    questions = [
        "How do these results relate to my current symptoms and medical history?",
    ]
    if above or below or critical:
        names = ", ".join(r["test_name"] for r in (critical + above + below)[:4])
        questions.append(f"What could explain the out-of-range values for {names}, and do any need repeat testing?")
    if impressions:
        questions.append("Based on the report's conclusion, are any follow-up tests or monitoring recommended?")
    questions.append("Do I need any lifestyle adjustments or routine follow-up checks?")

    return {
        "mode": "rule_based",
        "mode_label": "Rule-based & Verified Medical Dictionary Explanation",
        "overview": " ".join(overview_parts),
        "key_findings": key_findings,
        "conclusion_explanation": conclusion_explanation,
        "preserved_negations": preserved_negations,
        "preserved_uncertainties": preserved_uncertainties,
        "report_recommendations": [r["text"] for r in sections.get("recommendations", [])],
        "urgent_notices": sections.get("urgent_notices", []),
        "questions_for_doctor": questions,
        "warnings": warnings,
        "disclaimer": EDUCATIONAL_DISCLAIMER,
    }


def try_ollama_enrichment(
    raw_text: str,
    base_summary: Dict[str, Any],
    lab_results: List[Dict[str, Any]],
    ollama_model: str = Config.OLLAMA_MODEL,
    ollama_url: str = Config.OLLAMA_BASE_URL,
) -> Dict[str, Any]:
    """
    Use local Ollama LLM if enabled and running, strictly grounded in extracted data.
    Never modifies lab_results numbers, units, or reference ranges.
    """
    status = check_ollama_status(ollama_url, ollama_model)
    if not status["available"]:
        return base_summary

    safe_text = neutralize_prompt_injection(raw_text)[:4500]
    structured_snapshot = [
        {
            "test": r["test_name"],
            "value": f"{r['value_raw']} {r['unit'] or ''}".strip(),
            "range": r["ref_range_raw"],
            "status": r["status_label"],
            "page": r["page_number"],
        }
        for r in lab_results[:25]
    ]

    prompt = (
        "You are an educational medical report explainer. You MUST obey these rules:\n"
        "1. Do NOT diagnose diseases, prescribe medications, or recommend treatments.\n"
        "2. Do NOT alter any numbers, decimal points, units, or reference ranges.\n"
        "3. Preserve all medical negations (e.g. 'No evidence of fracture', 'Negative', 'Unremarkable').\n"
        "4. Preserve clinician uncertainty.\n"
        "5. Output ONLY valid JSON with keys: overview (string), conclusion_explanation (string), "
        "questions_for_doctor (array of up to 4 short strings).\n\n"
        f"STRUCTURED_RESULTS: {json.dumps(structured_snapshot)}\n"
        f"REPORT_TEXT_EXCERPT:\n{safe_text}\n"
    )

    try:
        model_to_use = ollama_model
        if not status["configured_model_ready"] and status["models"]:
            model_to_use = status["models"][0]

        resp = requests.post(
            f"{ollama_url.rstrip('/')}/api/generate",
            json={"model": model_to_use, "prompt": prompt, "stream": False, "format": "json"},
            timeout=25,
        )
        if resp.status_code == 200:
            payload = resp.json().get("response", "")
            parsed = json.loads(payload)
            enriched = dict(base_summary)
            if isinstance(parsed.get("overview"), str) and len(parsed["overview"]) > 20:
                enriched["overview"] = parsed["overview"]
            if isinstance(parsed.get("conclusion_explanation"), str) and len(parsed["conclusion_explanation"]) > 15:
                enriched["conclusion_explanation"] = parsed["conclusion_explanation"]
            if isinstance(parsed.get("questions_for_doctor"), list) and parsed["questions_for_doctor"]:
                enriched["questions_for_doctor"] = [str(q) for q in parsed["questions_for_doctor"][:5]]
            enriched["mode"] = "local_ai"
            enriched["mode_label"] = f"Local AI Explanation (Ollama: {model_to_use})"
            return enriched
    except Exception:
        pass

    return base_summary


def answer_report_question(
    question: str,
    report_data: Dict[str, Any],
    lab_results: List[Dict[str, Any]],
    term_explanations: List[Dict[str, Any]],
    summary: Dict[str, Any],
    lang: str = "en",
    use_ollama: bool = False,
    ollama_model: str = Config.OLLAMA_MODEL,
) -> Dict[str, Any]:
    """
    Answer 'Ask My Report' questions using the uploaded report as primary source,
    with deterministic search + medical dictionary + optional local Ollama.
    """
    q = (question or "").strip()
    if not q:
        return {"answer": "Please enter a question about your uploaded report.", "pages": [], "mode": "deterministic"}

    q_low = q.lower()
    pages_cited: List[int] = []

    # 1. Safety guard against diagnosis/medication requests
    if re.search(r"\b(prescribe|dosage|dose|medicine|tablet|which\s+drug|treat\s+my|cure|diagnose\s+me)\b", q_low):
        return {
            "answer": (
                "I cannot diagnose medical conditions, prescribe medicines, or recommend dosages. "
                "I can explain what terms, numbers, and written findings in your report mean so you can discuss them with your doctor."
            ),
            "pages": [],
            "mode": "safety_guard",
            "disclaimer": EDUCATIONAL_DISCLAIMER,
        }

    # 2. Optional local Ollama grounded Q&A
    if use_ollama:
        status = check_ollama_status(Config.OLLAMA_BASE_URL, ollama_model)
        if status["available"]:
            raw_pages = report_data.get("pages", [])
            context_text = "\n".join(
                f"[Page {p['page_number']}]\n{neutralize_prompt_injection(p.get('text', ''))[:1500]}"
                for p in raw_pages
            )[:4500]
            prompt = (
                "Answer the user's question ONLY using the provided medical report context and general educational definitions. "
                "Cite source page numbers. Never diagnose or prescribe treatment. If the report lacks enough information, say so clearly.\n\n"
                f"CONTEXT:\n{context_text}\n\n"
                f"LAB_RESULTS:\n{json.dumps([{k: r[k] for k in ('test_name','value_raw','unit','ref_range_raw','status_label','page_number')} for r in lab_results[:25]])}\n\n"
                f"QUESTION: {q}\n"
            )
            try:
                m_use = ollama_model if status["configured_model_ready"] else (status["models"][0] if status["models"] else ollama_model)
                resp = requests.post(
                    f"{Config.OLLAMA_BASE_URL.rstrip('/')}/api/generate",
                    json={"model": m_use, "prompt": prompt, "stream": False},
                    timeout=20,
                )
                if resp.status_code == 200:
                    ans = resp.json().get("response", "").strip()
                    if ans:
                        cited = [int(x) for x in re.findall(r"page\s*(\d+)", ans, re.I)]
                        return {
                            "answer": ans,
                            "pages": sorted(set(cited)),
                            "mode": f"local_ai ({m_use})",
                            "disclaimer": EDUCATIONAL_DISCLAIMER,
                        }
            except Exception:
                pass

    # 3. Deterministic grounded Q&A
    # Out-of-range / abnormal query
    if any(k in q_low for k in ("outside", "abnormal", "high", "low", "flag", "critical", "out of range")):
        flagged = [r for r in lab_results if r["status_label"] in ("AMBER", "RED")]
        if not flagged:
            if lab_results:
                return {
                    "answer": "None of the extracted test parameters with printed reference ranges were outside those limits.",
                    "pages": sorted({r["page_number"] for r in lab_results}),
                    "mode": "deterministic",
                    "disclaimer": EDUCATIONAL_DISCLAIMER,
                }
            return {
                "answer": "This report does not contain structured numerical test ranges to check for out-of-range values.",
                "pages": [],
                "mode": "deterministic",
                "disclaimer": EDUCATIONAL_DISCLAIMER,
            }
        lines = []
        for r in flagged:
            pages_cited.append(r["page_number"])
            lines.append(
                f"• {r['test_name']}: {r['value_raw']} {r['unit'] or ''} "
                f"({r['direction']}, printed range: {r['ref_range_raw'] or 'N/A'}) — Page {r['page_number']}"
            )
        return {
            "answer": "The following results fall outside the printed reference ranges or carry a flag:\n" + "\n".join(lines),
            "pages": sorted(set(pages_cited)),
            "mode": "deterministic",
            "disclaimer": EDUCATIONAL_DISCLAIMER,
        }

    # Conclusion / impression query
    if any(k in q_low for k in ("conclusion", "impression", "summary", "overall", "doctor say")):
        return {
            "answer": summary.get("conclusion_explanation") or summary.get("overview", ""),
            "pages": sorted({r["page_number"] for r in lab_results} or [1]),
            "mode": "deterministic",
            "disclaimer": EDUCATIONAL_DISCLAIMER,
        }

    # Questions for doctor
    if any(k in q_low for k in ("ask my doctor", "questions", "discuss")):
        qs = summary.get("questions_for_doctor", [])
        return {
            "answer": "Here are educational questions you can ask your doctor:\n" + "\n".join(f"• {x}" for x in qs),
            "pages": [],
            "mode": "deterministic",
            "disclaimer": EDUCATIONAL_DISCLAIMER,
        }

    # Term / page lookup inside report
    matched_results = []
    for r in lab_results:
        if r["test_name"].lower() in q_low or r["normalized_name"].lower() in q_low or any(
            w in r["test_name"].lower() for w in q_low.split() if len(w) > 3
        ):
            matched_results.append(r)

    if matched_results:
        parts = []
        for r in matched_results[:4]:
            pages_cited.append(r["page_number"])
            entry = find_term_entry(r["normalized_name"])
            meaning = entry["en"]["meaning"] if entry else ""
            parts.append(
                f"On Page {r['page_number']}, {r['test_name']} is reported as {r['value_raw']} {r['unit'] or ''} "
                f"(printed range: {r['ref_range_raw'] or 'not printed'}, status: {r['note']}). {meaning}"
            )
        return {
            "answer": "\n\n".join(parts),
            "pages": sorted(set(pages_cited)),
            "mode": "deterministic",
            "disclaimer": EDUCATIONAL_DISCLAIMER,
        }

    # Dictionary lookup for "what does X mean"
    for word_len_sort in sorted(q_low.replace("?", "").split(), key=len, reverse=True):
        if len(word_len_sort) >= 3:
            entry = find_term_entry(word_len_sort)
            if entry:
                loc = entry.get(lang, entry["en"])
                # Check if term appears on a page
                found_pages = []
                for p in report_data.get("pages", []):
                    if entry["term"].lower() in (p.get("text") or "").lower() or any(
                        a.lower() in (p.get("text") or "").lower() for a in entry.get("aliases", [])
                    ):
                        found_pages.append(p["page_number"])
                page_note = f" (Mentioned on Page {', '.join(map(str, found_pages))})" if found_pages else ""
                return {
                    "answer": f"{entry['term']} ({entry.get('full_form') or entry['term']}): {loc['meaning']} Purpose: {loc['purpose']}{page_note}",
                    "pages": found_pages,
                    "mode": "deterministic_dictionary",
                    "disclaimer": EDUCATIONAL_DISCLAIMER,
                }

    # Search raw pages for any keywords from the question
    keywords = [w for w in re.findall(r"[a-zA-Z0-9]{4,}", q_low) if w not in ("what", "does", "mean", "this", "report", "which", "page", "with", "from", "have", "about")]
    matching_lines = []
    for p in report_data.get("pages", []):
        for ln in (p.get("text") or "").splitlines():
            if any(kw in ln.lower() for kw in keywords):
                matching_lines.append((p["page_number"], ln.strip()))
                pages_cited.append(p["page_number"])

    if matching_lines:
        snippet = "\n".join(f"• Page {pg}: {ln}" for pg, ln in matching_lines[:5])
        return {
            "answer": f"Here is what the report states related to your question:\n{snippet}",
            "pages": sorted(set(pages_cited)),
            "mode": "deterministic_search",
            "disclaimer": EDUCATIONAL_DISCLAIMER,
        }

    return {
        "answer": "The uploaded report does not contain enough information to answer that question reliably.",
        "pages": [],
        "mode": "deterministic",
        "disclaimer": EDUCATIONAL_DISCLAIMER,
    }

