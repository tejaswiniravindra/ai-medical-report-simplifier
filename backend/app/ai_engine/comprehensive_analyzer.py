import json
import re
from collections import Counter
from typing import Any, Dict, List, Optional
import requests

from backend.app.config import Config
from backend.app.utils.privacy import neutralize_prompt_injection

STOPWORDS = {
    "the", "and", "for", "that", "this", "with", "from", "have", "were", "been", "are", "was",
    "will", "would", "could", "should", "into", "about", "there", "their", "which", "when",
    "where", "while", "these", "those", "them", "they", "what", "also", "more", "most", "some",
    "such", "than", "then", "only", "very", "just", "over", "under", "each", "other", "page",
    "sheet", "slide", "section", "document", "report", "file", "data", "table", "value", "values",
}


def get_ai_provider_status(settings: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Check configured backend AI providers without exposing any secret keys."""
    provider_pref = Config.AI_PROVIDER
    has_openai = bool(Config.OPENAI_API_KEY.strip())
    has_gemini = bool(Config.GEMINI_API_KEY.strip())

    ollama_ready = False
    ollama_models: List[str] = []
    if Config.OLLAMA_ENABLED and (not settings or settings.get("ollama_enabled", True)):
        try:
            r = requests.get(f"{Config.OLLAMA_BASE_URL.rstrip('/')}/api/tags", timeout=1.2)
            if r.status_code == 200:
                ollama_models = [m.get("name", "") for m in r.json().get("models", [])]
                ollama_ready = True
        except Exception:
            pass

    active_provider = None
    if provider_pref == "openai" and has_openai:
        active_provider = "openai"
    elif provider_pref == "gemini" and has_gemini:
        active_provider = "gemini"
    elif provider_pref == "ollama" and ollama_ready:
        active_provider = "ollama"
    elif provider_pref == "auto":
        if has_gemini:
            active_provider = "gemini"
        elif has_openai:
            active_provider = "openai"
        elif ollama_ready:
            active_provider = "ollama"

    return {
        "active_provider": active_provider,
        "openai_configured": has_openai,
        "gemini_configured": has_gemini,
        "ollama_available": ollama_ready,
        "ollama_models": ollama_models,
        "config_instructions": (
            "No external AI API key or running Ollama instance was detected. "
            "To enable AI-powered synthesis, set GEMINI_API_KEY or OPENAI_API_KEY in a backend .env file "
            "(never in frontend code) and restart the Flask server, or start local Ollama."
        ),
    }


def _call_ai_json(prompt: str, provider: str, model_override: Optional[str] = None) -> Optional[Dict[str, Any]]:
    """Invoke configured backend AI provider and parse JSON cleanly."""
    try:
        if provider == "openai" and Config.OPENAI_API_KEY:
            resp = requests.post(
                "https://api.openai.com/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {Config.OPENAI_API_KEY}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": Config.OPENAI_MODEL,
                    "messages": [
                        {"role": "system", "content": "Return ONLY valid JSON. Never invent numbers or facts not present in the source."},
                        {"role": "user", "content": prompt},
                    ],
                    "response_format": {"type": "json_object"},
                    "temperature": 0.2,
                },
                timeout=30,
            )
            if resp.status_code == 200:
                content = resp.json()["choices"][0]["message"]["content"]
                return json.loads(content)

        if provider == "gemini" and Config.GEMINI_API_KEY:
            model = Config.GEMINI_MODEL
            resp = requests.post(
                f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={Config.GEMINI_API_KEY}",
                json={
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {"responseMimeType": "application/json", "temperature": 0.2},
                },
                timeout=30,
            )
            if resp.status_code == 200:
                txt = resp.json()["candidates"][0]["content"]["parts"][0]["text"]
                return json.loads(txt)

        if provider == "ollama":
            model = model_override or Config.OLLAMA_MODEL
            resp = requests.post(
                f"{Config.OLLAMA_BASE_URL.rstrip('/')}/api/generate",
                json={"model": model, "prompt": prompt, "stream": False, "format": "json"},
                timeout=30,
            )
            if resp.status_code == 200:
                return json.loads(resp.json().get("response", "{}"))
    except Exception:
        return None
    return None


def _extract_entities_and_topics(combined_text: str) -> Dict[str, Any]:
    dates = sorted(
        set(
            re.findall(
                r"\b(?:\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4}|\d{4}-\d{2}-\d{2}|"
                r"\d{1,2}[-\s]+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*[-\s,]+\d{2,4}|"
                r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},?\s+\d{4})\b",
                combined_text,
                re.I,
            )
        )
    )[:20]

    urls = sorted(set(re.findall(r"https?://[^\s<>\"]+", combined_text)))[:15]
    emails = sorted(set(re.findall(r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b", combined_text)))[:15]
    currencies = sorted(set(re.findall(r"(?:₹|\$|€|£|USD|INR|EUR)\s?\d+(?:,\d{3})*(?:\.\d+)?", combined_text)))[:20]

    # Capitalized multi-word phrases (potential names, organizations, headings, proper nouns)
    cap_phrases = re.findall(r"\b[A-Z][a-z]{2,}(?:\s+[A-Z][a-z]{2,}){1,3}\b", combined_text)
    entity_counts = Counter(cap_phrases)
    named_entities = [k for k, _ in entity_counts.most_common(15)]

    # Top recurring meaningful words -> topics & themes
    words = [
        w.lower()
        for w in re.findall(r"\b[A-Za-z][A-Za-z0-9\-]{3,}\b", combined_text)
        if w.lower() not in STOPWORDS
    ]
    topic_counts = Counter(words).most_common(15)
    topics = [{"topic": w, "mentions": c} for w, c in topic_counts]

    return {
        "dates": dates,
        "urls": urls,
        "emails": emails,
        "monetary_values": currencies,
        "named_entities": named_entities,
        "topics": topics,
    }


def _find_duplicate_lines(pages: List[Dict[str, Any]]) -> List[str]:
    counts: Counter = Counter()
    for p in pages:
        for ln in (p.get("text") or "").splitlines():
            clean = " ".join(ln.split())
            if len(clean) >= 24:
                counts[clean] += 1
    return [f"\"{txt[:90]}\" (appears {cnt} times)" for txt, cnt in counts.most_common(5) if cnt >= 2]


def build_comprehensive_analysis(
    filename: str,
    file_type: str,
    file_size: int,
    extraction: Dict[str, Any],
    lab_results: Optional[List[Dict[str, Any]]] = None,
    medical_sections: Optional[Dict[str, Any]] = None,
    settings: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Build a rich, file-type-adaptive, zero-fabrication comprehensive analysis report
    across PDF, DOCX/DOC, XLSX/XLS, CSV, TXT, MD, JSON, XML, PPTX/PPT, and Images.
    """
    ext = file_type.lower().lstrip(".")
    pages: List[Dict[str, Any]] = extraction.get("pages") or []
    tables: List[Dict[str, Any]] = extraction.get("tables") or []
    meta: Dict[str, Any] = extraction.get("structured_meta") or {}
    warnings: List[str] = list(extraction.get("warnings") or [])
    ext_status = extraction.get("extraction_status", "complete")

    combined_text = "\n\n".join(p.get("text") or "" for p in pages)
    word_count = len(re.findall(r"\S+", combined_text))
    char_count = len(combined_text)
    line_count = len([ln for ln in combined_text.splitlines() if ln.strip()])

    entities_info = _extract_entities_and_topics(combined_text)
    duplicate_lines = _find_duplicate_lines(pages)

    # Build section-by-section breakdown (page / sheet / slide / heading)
    section_breakdown: List[Dict[str, Any]] = []
    for p in pages:
        ptxt = (p.get("text") or "").strip()
        first_sentences = " ".join(re.split(r"(?<=[.!?])\s+", ptxt)[:2])[:260]
        section_breakdown.append(
            {
                "ref": p.get("label") or f"Section {p.get('page_number', 1)}",
                "page_number": p.get("page_number", 1),
                "word_count": len(ptxt.split()),
                "used_ocr": bool(p.get("used_ocr")),
                "ocr_confidence": p.get("avg_confidence", 99.0),
                "summary": first_sentences or "No readable text in this section.",
            }
        )

    key_findings: List[str] = []
    trends_and_patterns: List[str] = []
    missing_gaps: List[str] = []
    inconsistencies: List[str] = []
    potential_errors: List[str] = []
    important_insights: List[str] = []
    risks_and_limitations: List[str] = []
    recommendations: List[str] = []
    charts_data: List[Dict[str, Any]] = []

    # 1. Tabular & Numerical Statistics (Excel, CSV, PDF tables, DOCX tables, JSON arrays, XML records)
    total_rows_all = sum(t.get("total_rows", 0) for t in tables)
    total_dup_rows = sum(t.get("duplicate_rows", 0) for t in tables)
    total_missing_cells = sum(t.get("total_missing_cells", 0) for t in tables)
    all_numeric_stats: List[Dict[str, Any]] = []

    for tbl in tables:
        src = tbl.get("source_ref", tbl.get("title", "Table"))
        if tbl.get("duplicate_rows", 0) > 0:
            potential_errors.append(f"[{src}] Detected {tbl['duplicate_rows']} exact duplicate row(s).")
        if tbl.get("missing_by_col"):
            cols_str = ", ".join(f"{c} ({cnt} missing)" for c, cnt in list(tbl["missing_by_col"].items())[:6])
            missing_gaps.append(f"[{src}] Missing values found in columns: {cols_str}.")

        for ns in tbl.get("numeric_stats", []):
            all_numeric_stats.append({"source": src, **ns})
            key_findings.append(
                f"[{src}] Column '{ns['column']}': Total = {ns['sum']}, Average = {ns['mean']}, "
                f"Range = [{ns['min']} to {ns['max']}] across {ns['count']} records."
            )
            if ns.get("trend") and ns["trend"] != "stable":
                trends_and_patterns.append(f"[{src}] '{ns['column']}' shows a {ns['trend']} trend from first half to second half of rows.")
            if ns.get("outliers"):
                inconsistencies.append(
                    f"[{src}] Potential outlier(s) detected in '{ns['column']}': {', '.join(map(str, ns['outliers']))}."
                )

            # Build Bar/Comparison chart data for first 20 rows of first numeric column per table
            if len(charts_data) < 3 and tbl.get("rows") and ns["column"] in tbl.get("columns", []):
                col_idx = tbl["columns"].index(ns["column"])
                label_idx = 0 if col_idx != 0 else (1 if len(tbl["columns"]) > 1 else 0)
                pts = []
                for r_i, row in enumerate(tbl["rows"][:18]):
                    try:
                        val_f = float(str(row[col_idx]).replace(",", "").lstrip("₹$€£ ").strip())
                        lbl = str(row[label_idx])[:18] if label_idx < len(row) and row[label_idx] else f"Row {r_i+1}"
                        pts.append({"label": lbl, "value": val_f})
                    except Exception:
                        continue
                if pts:
                    charts_data.append(
                        {
                            "title": f"{tbl['title']} — {ns['column']}",
                            "type": "bar",
                            "xKey": "label",
                            "yKey": "value",
                            "data": pts,
                        }
                    )

        for cs in tbl.get("categorical_stats", []):
            top = cs["top_values"][0] if cs.get("top_values") else None
            if top:
                trends_and_patterns.append(
                    f"[{src}] '{cs['column']}' has {cs['unique_count']} unique value(s); most frequent is '{top['value']}' ({top['count']} rows, {top['percentage']}%)."
                )
            if len(charts_data) < 3 and len(cs.get("top_values", [])) >= 2:
                charts_data.append(
                    {
                        "title": f"{tbl['title']} — {cs['column']} Distribution",
                        "type": "pie",
                        "data": [{"name": tv["value"][:22], "value": tv["count"]} for tv in cs["top_values"]],
                    }
                )

    # 2. Format-Adaptive Detailed Explanation & Findings
    if ext in ("xlsx", "xls"):
        sheets_meta = meta.get("sheets", [])
        detail_text = (
            f"This Excel workbook ({ext.upper()}) contains {len(tables)} non-empty worksheet(s) totaling {total_rows_all} row(s). "
            + (
                "Worksheets analysed: " + ", ".join(f"{s['sheet']} ({s['rows']} rows x {s['columns']} cols)" for s in sheets_meta)
                if sheets_meta
                else ""
            )
        )
        if not all_numeric_stats:
            missing_gaps.append("No predominantly numerical columns were detected for aggregate totals/averages.")

    elif ext == "csv":
        t0 = tables[0] if tables else {}
        detail_text = (
            f"This CSV dataset uses delimiter '{meta.get('delimiter', ',')}' and contains {t0.get('total_rows', 0)} row(s) "
            f"across {t0.get('total_cols', 0)} column(s): {', '.join(t0.get('columns', [])[:12])}."
        )

    elif ext == "json":
        sch = meta.get("schema", {})
        detail_text = (
            f"Valid JSON document with root type '{sch.get('type', 'unknown')}' and maximum nesting depth {sch.get('max_depth', 0)}. "
            + (f"Top-level keys ({sch.get('key_count', 0)}): {', '.join(sch.get('keys', [])[:15])}." if sch.get("keys") else f"Array length: {sch.get('length', 0)} items.")
        )
        for inc in meta.get("inconsistencies", []):
            inconsistencies.append(inc)
        key_findings.append(detail_text)

    elif ext == "xml":
        detail_text = (
            f"Well-formed XML document with root element <{meta.get('root_tag', 'root')}>, "
            f"{meta.get('unique_tags', 0)} unique tag name(s), and attributes: {', '.join(meta.get('attributes', [])[:12]) or 'none'}."
        )
        key_findings.append(detail_text)

    elif ext in ("pptx", "ppt"):
        titles = meta.get("slide_titles", [])
        detail_text = (
            f"Presentation containing {len(pages)} slide(s). "
            + (f"Slide titles: {' | '.join(titles[:10])}." if titles else "")
        )
        for sb in section_breakdown[:8]:
            key_findings.append(f"[{sb['ref']}] {sb['summary']}")

    elif ext in ("docx", "doc"):
        heads = [h["text"] for h in meta.get("headings", [])]
        detail_text = (
            f"Word document ({ext.upper()}) with {meta.get('paragraph_count', line_count)} paragraph(s), "
            f"{len(tables)} embedded table(s), and {len(heads)} heading(s)."
            + (f" Key headings: {', '.join(heads[:8])}." if heads else "")
        )
        for sb in section_breakdown[:8]:
            key_findings.append(f"[{sb['ref']}] {sb['summary']}")

    elif ext in ("png", "jpg", "jpeg"):
        avg_c = pages[0].get("avg_confidence", 0.0) if pages else 0.0
        detail_text = (
            f"Image file ({meta.get('width', '?')}x{meta.get('height', '?')}px, {ext.upper()}) processed via OpenCV preprocessing and Tesseract OCR. "
            f"Extracted {word_count} word(s) with average OCR confidence {avg_c}%."
        )
        if word_count > 0:
            key_findings.append(f"OCR extracted {line_count} readable line(s) ({word_count} words) at {avg_c}% average confidence.")
        else:
            missing_gaps.append("No readable text was detected in the image; visual objects cannot be diagnosed or interpreted beyond OCR text.")

    elif ext == "pdf":
        ocr_pages = [p["page_number"] for p in pages if p.get("used_ocr")]
        detail_text = (
            f"PDF document with {len(pages)} page(s), {word_count} total words, and {len(tables)} detected table(s). "
            + (f"Scanned OCR was automatically applied on page(s): {', '.join(map(str, ocr_pages))}." if ocr_pages else "All pages contained extractable digital text.")
        )
        for sb in section_breakdown[:8]:
            key_findings.append(f"[{sb['ref']}] {sb['summary']}")

    else:  # txt, md
        heads = [h["text"] for h in meta.get("headings", [])]
        detail_text = (
            f"Plain text / Markdown document ({ext.upper()}) containing {line_count} non-empty line(s) and {word_count} word(s)."
            + (f" Headings: {', '.join(heads[:8])}." if heads else "")
        )
        for sb in section_breakdown[:6]:
            key_findings.append(f"[{sb['ref']}] {sb['summary']}")

    # 3. Incorporate medical findings cleanly when lab_results or medical_sections are present
    if lab_results:
        flagged = [r for r in lab_results if r.get("status_label") in ("AMBER", "RED")]
        key_findings.insert(
            0,
            f"Identified {len(lab_results)} structured clinical test parameter(s); {len(flagged)} fall outside printed ranges or carry laboratory flags.",
        )
        for r in flagged[:6]:
            inconsistencies.append(
                f"[Page {r['page_number']}] {r['test_name']}: {r['value_raw']} {r.get('unit') or ''} ({r['direction']}, range: {r.get('ref_range_raw') or 'unavailable'})."
            )
    if medical_sections and medical_sections.get("negations"):
        for n in medical_sections["negations"][:4]:
            important_insights.append(f"[Page {n['page']}] Preserved negative clinical statement: \"{n['line']}\"")

    # 4. General anomalies, duplicates, gaps, insights, risks, recommendations
    if duplicate_lines:
        potential_errors.extend([f"Repeated line detected: {d}" for d in duplicate_lines])

    if not missing_gaps:
        missing_gaps.append("No structural missing-cell gaps detected in the extracted content.")
    if not inconsistencies:
        inconsistencies.append("No obvious numerical outliers or structural schema mismatches detected.")
    if not potential_errors:
        potential_errors.append("No duplicate rows or malformed syntax errors detected.")

    if warnings:
        risks_and_limitations.extend(warnings)
    if ext_status != "complete":
        risks_and_limitations.append(
            f"Extraction status is '{ext_status}'; verify source pages where OCR or legacy binary extraction was partial."
        )

    # Insights
    if entities_info["topics"]:
        top_topics_str = ", ".join(f"{t['topic']} ({t['mentions']})" for t in entities_info["topics"][:6])
        important_insights.append(f"Primary recurring themes/terms: {top_topics_str}.")
    if all_numeric_stats:
        important_insights.append(
            f"Numerical analysis computed exact statistics across {len(all_numeric_stats)} quantitative column(s) without estimation."
        )
    if entities_info["dates"]:
        important_insights.append(f"Referenced dates found in document: {', '.join(entities_info['dates'][:6])}.")
    if not important_insights:
        important_insights.append("Content was extracted cleanly; review the Extracted Content tab for full line-by-line inspection.")

    # Actionable recommendations grounded in real observations
    if total_missing_cells > 0:
        recommendations.append(f"Review and fill {total_missing_cells} missing cell(s) before relying on aggregate averages or totals.")
    if total_dup_rows > 0:
        recommendations.append(f"Deduplicate {total_dup_rows} repeated row(s) to prevent double-counting in totals.")
    if any(p.get("used_ocr") and p.get("avg_confidence", 100) < 78 for p in pages):
        recommendations.append("Verify low-confidence OCR values against the original image/page preview.")
    if lab_results and any(r.get("status_label") in ("AMBER", "RED") for r in lab_results):
        recommendations.append("Share flagged out-of-range or critical laboratory values with a qualified healthcare professional.")
    if not recommendations:
        recommendations.append("Export the structured PDF/CSV/Excel report for documentation or ask follow-up questions in Ask My Report.")

    # AI Enrichment (Chunked map-reduce when external key or Ollama is configured)
    ai_info = get_ai_provider_status(settings)
    ai_status = "extraction_based"
    ai_provider_label = "Deterministic Extraction & Statistical Engine (No AI API Key Configured)"
    ai_config_note: Optional[str] = ai_info["config_instructions"]

    exec_summary = (
        f"Analysed '{filename}' ({ext.upper()}, {round(file_size / 1024, 1)} KB) across {len(pages)} page/section(s) "
        f"and {len(tables)} structured table(s) ({word_count} words extracted). {detail_text}"
    )
    final_conclusion = (
        f"Extraction and analysis of '{filename}' completed with status '{ext_status}'. "
        + (
            f"Statistical metrics were calculated on {total_rows_all} row(s) across {len(all_numeric_stats)} numeric field(s)."
            if all_numeric_stats
            else f"All {len(pages)} section(s) were indexed for search, topic extraction, and grounded Q&A."
        )
    )

    if ai_info["active_provider"] and combined_text.strip():
        provider = ai_info["active_provider"]
        # Chunking for large documents (~3500 chars per chunk, up to 6 chunks to stay responsive)
        chunk_notes: List[str] = []
        raw_chunks: List[str] = []
        cur_buf = ""
        for p in pages:
            tagged = f"[{p.get('label') or 'Page ' + str(p.get('page_number', 1))}]\n{neutralize_prompt_injection(p.get('text') or '')}\n"
            if len(cur_buf) + len(tagged) > 3500 and cur_buf:
                raw_chunks.append(cur_buf)
                cur_buf = tagged
            else:
                cur_buf += tagged
        if cur_buf:
            raw_chunks.append(cur_buf)

        if len(raw_chunks) > 1:
            for idx, ch in enumerate(raw_chunks[:6]):
                ch_prompt = (
                    "Summarize the key facts, entities, numbers, and anomalies from this document chunk. "
                    "Preserve [Page/Sheet/Slide] references. Return JSON {\"summary\": string, \"highlights\": [string]}.\n\n"
                    f"CHUNK {idx+1}/{len(raw_chunks)}:\n{ch[:3800]}"
                )
                ch_res = _call_ai_json(ch_prompt, provider)
                if ch_res and ch_res.get("summary"):
                    chunk_notes.append(f"Chunk {idx+1}: {ch_res['summary']}")

        synthesis_context = "\n".join(chunk_notes) if chunk_notes else raw_chunks[0][:4200]
        stats_snapshot = json.dumps(all_numeric_stats[:12]) if all_numeric_stats else "None"
        synth_prompt = (
            "You are a precise document analysis assistant. Never invent numbers or facts not in the context. "
            "Return ONLY valid JSON with keys: executive_summary (string), detailed_content_explanation (string), "
            "important_insights (array of 3-5 strings), recommendations (array of 3-5 strings), final_conclusion (string).\n\n"
            f"FILE: {filename} ({ext.upper()})\n"
            f"COMPUTED_STATS: {stats_snapshot}\n"
            f"CONTENT_CONTEXT:\n{synthesis_context}\n"
        )
        ai_res = _call_ai_json(synth_prompt, provider)
        if ai_res:
            if isinstance(ai_res.get("executive_summary"), str) and len(ai_res["executive_summary"]) > 20:
                exec_summary = ai_res["executive_summary"]
            if isinstance(ai_res.get("detailed_content_explanation"), str) and len(ai_res["detailed_content_explanation"]) > 20:
                detail_text = ai_res["detailed_content_explanation"]
            if isinstance(ai_res.get("important_insights"), list) and ai_res["important_insights"]:
                important_insights = [str(x) for x in ai_res["important_insights"][:6]]
            if isinstance(ai_res.get("recommendations"), list) and ai_res["recommendations"]:
                recommendations = [str(x) for x in ai_res["recommendations"][:6]]
            if isinstance(ai_res.get("final_conclusion"), str) and len(ai_res["final_conclusion"]) > 15:
                final_conclusion = ai_res["final_conclusion"]
            ai_status = "ai_powered"
            ai_provider_label = f"AI Analysis ({provider.upper()})"
            ai_config_note = None

    return {
        "file_overview": {
            "filename": filename,
            "file_type": ext.upper(),
            "file_size_bytes": file_size,
            "file_size_readable": f"{file_size / (1024 * 1024):.2f} MB" if file_size >= 1024 * 1024 else f"{max(1, round(file_size / 1024))} KB",
            "page_or_section_count": len(pages),
            "table_count": len(tables),
            "total_rows": total_rows_all,
            "word_count": word_count,
            "line_count": line_count,
            "char_count": char_count,
            "extraction_status": ext_status,
        },
        "ai_status": ai_status,
        "ai_provider_label": ai_provider_label,
        "ai_configuration_note": ai_config_note,
        "executive_summary": exec_summary,
        "detailed_content_explanation": detail_text,
        "section_breakdown": section_breakdown,
        "key_findings": key_findings[:20],
        "topics_and_themes": entities_info["topics"],
        "entities_and_references": {
            "named_entities": entities_info["named_entities"],
            "dates": entities_info["dates"],
            "emails": entities_info["emails"],
            "urls": entities_info["urls"],
            "monetary_values": entities_info["monetary_values"],
        },
        "statistical_analysis": {
            "numeric_columns": all_numeric_stats,
            "total_rows_analysed": total_rows_all,
            "total_missing_cells": total_missing_cells,
            "total_duplicate_rows": total_dup_rows,
            "charts": charts_data,
        },
        "tables_analysis": tables,
        "trends_and_patterns": trends_and_patterns or ["No strong numerical or categorical skew patterns detected."],
        "missing_info_and_gaps": missing_gaps,
        "inconsistencies_and_anomalies": inconsistencies,
        "potential_errors_and_duplicates": potential_errors,
        "important_insights": important_insights,
        "risks_and_limitations": risks_and_limitations or ["Analysis reflects extracted document contents only; verify source formatting where applicable."],
        "recommendations": recommendations,
        "final_conclusion": final_conclusion,
    }


def answer_comprehensive_question(
    question: str,
    pages: List[Dict[str, Any]],
    analysis: Dict[str, Any],
    settings: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Grounded Q&A across ANY uploaded file type (PDF, DOCX, XLSX, CSV, JSON, XML, PPTX, TXT, MD, Image)."""
    q = (question or "").strip()
    if not q:
        return {"answer": "Please enter a question about the uploaded file.", "pages": [], "mode": "deterministic"}

    q_low = q.lower()
    tables = analysis.get("tables_analysis", [])
    stats = analysis.get("statistical_analysis", {}).get("numeric_columns", [])

    # 1. Statistical / tabular queries directly against computed pandas stats
    if any(k in q_low for k in ("total", "sum", "average", "mean", "median", "min", "max", "highest", "lowest", "statistic", "columns", "rows", "missing", "duplicate")):
        if stats or tables:
            lines = []
            for ns in stats:
                if ns["column"].lower() in q_low or any(k in q_low for k in ("statistic", "all", "summary", "total", "average", "mean", "highest", "lowest", "max", "min")):
                    lines.append(
                        f"• {ns['source']} → '{ns['column']}': Total = {ns['sum']}, Mean = {ns['mean']}, "
                        f"Median = {ns['median']}, Min = {ns['min']}, Max = {ns['max']} ({ns['count']} values, trend: {ns['trend']})"
                    )
            for t in tables:
                if "missing" in q_low or "duplicate" in q_low or "rows" in q_low or "columns" in q_low:
                    lines.append(
                        f"• {t['title']}: {t['total_rows']} rows x {t['total_cols']} columns ({', '.join(t['columns'])}), "
                        f"Missing cells: {t['total_missing_cells']}, Duplicate rows: {t['duplicate_rows']}"
                    )
            if lines:
                return {"answer": "\n".join(lines[:10]), "pages": [1], "mode": "computed_statistics"}

    # 2. Summary / conclusion / recommendations / risks queries
    if any(k in q_low for k in ("summary", "executive", "about", "overview")):
        return {"answer": analysis.get("executive_summary", ""), "pages": [1], "mode": "document_analysis"}
    if any(k in q_low for k in ("conclusion", "takeaway", "final")):
        return {"answer": analysis.get("final_conclusion", ""), "pages": [1], "mode": "document_analysis"}
    if any(k in q_low for k in ("recommend", "next step", "action")):
        recs = analysis.get("recommendations", [])
        return {"answer": "Recommendations from the document analysis:\n" + "\n".join(f"• {r}" for r in recs), "pages": [], "mode": "document_analysis"}
    if any(k in q_low for k in ("anomal", "error", "inconsist", "outlier", "gap")):
        items = analysis.get("inconsistencies_and_anomalies", []) + analysis.get("potential_errors_and_duplicates", [])
        return {"answer": "\n".join(f"• {x}" for x in items[:8]), "pages": [], "mode": "document_analysis"}

    # 3. AI provider grounded Q&A if configured
    ai_info = get_ai_provider_status(settings)
    if ai_info["active_provider"]:
        keywords = [w for w in re.findall(r"[A-Za-z0-9]{3,}", q_low) if w not in STOPWORDS]
        scored_pages = []
        for p in pages:
            txt = p.get("text") or ""
            score = sum(1 for kw in keywords if kw in txt.lower())
            scored_pages.append((score, p))
        scored_pages.sort(key=lambda x: -x[0])
        ctx = "\n\n".join(
            f"[{p.get('label') or 'Page ' + str(p['page_number'])}]\n{neutralize_prompt_injection(p.get('text', ''))[:1600]}"
            for _, p in scored_pages[:3]
        )
        prompt = (
            "Answer the user's question strictly using the provided document excerpts and computed stats. "
            "Cite page/sheet/slide labels. If the answer is not in the document, state that clearly. "
            "Return JSON {\"answer\": string, \"cited_pages\": [integer]}.\n\n"
            f"STATS: {json.dumps(stats[:8])}\nEXCERPTS:\n{ctx}\n\nQUESTION: {q}"
        )
        res = _call_ai_json(prompt, ai_info["active_provider"])
        if res and res.get("answer"):
            return {
                "answer": str(res["answer"]),
                "pages": [int(x) for x in res.get("cited_pages", []) if isinstance(x, int)],
                "mode": f"ai_{ai_info['active_provider']}",
            }

    # 4. Exact keyword & fuzzy line search across all extracted pages/sheets/slides
    keywords = [w for w in re.findall(r"[A-Za-z0-9]{3,}", q_low) if w not in STOPWORDS]
    hits = []
    pages_cited = []
    for p in pages:
        pnum = p.get("page_number", 1)
        label = p.get("label") or f"Page {pnum}"
        for ln in (p.get("text") or "").splitlines():
            ln_s = ln.strip()
            if not ln_s:
                continue
            score = sum(1 for kw in keywords if kw in ln_s.lower())
            if score > 0:
                hits.append((score, pnum, label, ln_s))

    hits.sort(key=lambda x: -x[0])
    if hits:
        for _, pnum, _, _ in hits[:6]:
            pages_cited.append(pnum)
        answer_lines = [f"• [{lbl}] {ln[:220]}" for _, _, lbl, ln in hits[:6]]
        return {
            "answer": "Here is what the uploaded document states:\n" + "\n".join(answer_lines),
            "pages": sorted(set(pages_cited)),
            "mode": "grounded_search",
        }

    return {
        "answer": "The uploaded file does not contain enough matching information to answer that question.",
        "pages": [],
        "mode": "grounded_search",
    }

