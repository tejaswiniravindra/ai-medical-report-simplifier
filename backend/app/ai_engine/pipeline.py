import json
import threading
from pathlib import Path
from typing import Dict, Any, Set

from backend.app.config import Config
from backend.app.database.db import SessionLocal
from backend.app.models.entities import Report, TestResult, TermExplanation, StoredAsset
from backend.app.ocr.extractor import extract_document_pages
from backend.app.nlp.parser import (
    extract_report_date,
    detect_report_category,
    extract_narrative_sections,
    extract_lab_results,
    extract_medical_terms_from_text,
)
from backend.app.ai_engine.explainer import build_rule_based_summary, try_ollama_enrichment
from backend.app.ai_engine.comprehensive_analyzer import build_comprehensive_analysis
from backend.app.ai_engine.medical_analyzer import build_medical_only_analysis
from backend.app.translation.translator import localize_report_summary
from backend.app.utils.privacy import mask_sensitive_identifiers, get_settings

_CANCEL_FLAGS: Set[str] = set()
_LOCK = threading.Lock()


def request_cancel(report_id: str) -> None:
    with _LOCK:
        _CANCEL_FLAGS.add(report_id)


def is_cancelled(report_id: str) -> bool:
    with _LOCK:
        return report_id in _CANCEL_FLAGS


def clear_cancel(report_id: str) -> None:
    with _LOCK:
        _CANCEL_FLAGS.discard(report_id)


def _update_progress(report_id: str, stage: str, percent: int, status: str = "processing", error: str = None) -> None:
    db = SessionLocal()
    try:
        rep = db.query(Report).filter(Report.id == report_id).first()
        if rep:
            rep.progress_stage = stage
            rep.progress_percent = max(0, min(100, int(percent)))
            rep.status = status
            if error is not None:
                rep.error_message = error
            db.commit()
    finally:
        db.close()


def run_analysis_pipeline(report_id: str, language: str = "en", use_ai: bool = True) -> None:
    clear_cancel(report_id)
    settings = get_settings()
    db = SessionLocal()
    try:
        rep = db.query(Report).filter(Report.id == report_id).first()
        if not rep:
            return
        file_path = Path(rep.storage_path)
        file_type = rep.file_type
        file_size = rep.file_size
        orig_name = rep.display_name
        pages_dir = Path(rep.pages_dir)
        mask_info = rep.mask_patient_info
        if not file_path.exists():
            src_asset = db.query(StoredAsset).filter(StoredAsset.key == f"source:{report_id}").first()
            if src_asset and src_asset.data:
                file_path.parent.mkdir(parents=True, exist_ok=True)
                file_path.write_bytes(src_asset.data)
        pages_dir.mkdir(parents=True, exist_ok=True)
    finally:
        db.close()

    try:
        _update_progress(report_id, "reading_pages", 12)
        if is_cancelled(report_id):
            _update_progress(report_id, "cancelled", 0, status="cancelled")
            return

        def _page_cb(cur: int, total: int):
            pct = 15 + int((cur / max(1, total)) * 32)
            _update_progress(report_id, "extracting_text", pct)

        ocr_out = extract_document_pages(
            file_path=file_path,
            file_type=file_type,
            pages_dir=pages_dir,
            lang_hint=language,
            progress_cb=_page_cb,
            cancel_check=lambda: is_cancelled(report_id),
        )

        pages = ocr_out["pages"]
        if mask_info and file_type.lower() in ("pdf", "jpg", "jpeg", "png"):
            for p in pages:
                p["text"] = mask_sensitive_identifiers(p.get("text") or "")

        combined_text = "\n\n".join(p.get("text") or "" for p in pages)
        has_tables = bool(ocr_out.get("tables"))
        if not combined_text.strip() and not has_tables:
            err_msg = (
                "No readable text could be extracted from this image. Please upload a clearer, well-lit image containing readable report text."
                if file_type.lower() in ("png", "jpg", "jpeg")
                else "No readable text or tabular data could be extracted from this file."
            )
            _update_progress(
                report_id,
                "error",
                100,
                status="error",
                error=err_msg,
            )
            return

        _update_progress(report_id, "identifying_terms", 54)
        if is_cancelled(report_id):
            _update_progress(report_id, "cancelled", 0, status="cancelled")
            return

        report_date = extract_report_date(combined_text)
        ext_low = file_type.lower()
        if ext_low in ("xlsx", "xls", "csv", "json", "xml", "pptx", "ppt", "md", "txt", "docx", "doc"):
            # Check if document is medical; otherwise use clear document-type category
            med_cat = detect_report_category(combined_text)
            if med_cat == "General Laboratory Report" and not any(
                k in combined_text.lower() for k in ("haemoglobin", "hemoglobin", "creatinine", "bilirubin", "thyroid", "platelet")
            ):
                fmt_names = {
                    "xlsx": "Excel Workbook (XLSX)",
                    "xls": "Excel Workbook (XLS)",
                    "csv": "CSV Dataset",
                    "json": "JSON Structured Data",
                    "xml": "XML Document",
                    "pptx": "PowerPoint Presentation",
                    "ppt": "PowerPoint Presentation",
                    "docx": "Word Document (DOCX)",
                    "doc": "Word Document (DOC)",
                    "md": "Markdown Document",
                    "txt": "Text Document",
                }
                report_category = fmt_names.get(ext_low, f"{ext_low.upper()} Document")
            else:
                report_category = med_cat
        else:
            report_category = detect_report_category(combined_text)

        sections = extract_narrative_sections(pages)

        _update_progress(report_id, "checking_ranges", 66)
        lab_results = extract_lab_results(pages)
        term_explanations = extract_medical_terms_from_text(pages, lab_results)

        _update_progress(report_id, "generating_explanations", 78)
        if is_cancelled(report_id):
            _update_progress(report_id, "cancelled", 0, status="cancelled")
            return

        # Build comprehensive adaptive analysis across all file types (with chunked AI if configured)
        comprehensive = build_comprehensive_analysis(
            filename=orig_name,
            file_type=file_type,
            file_size=file_size,
            extraction=ocr_out,
            lab_results=lab_results,
            medical_sections=sections,
            settings=settings,
        )

        # Build strict medical-only analysis (no patient/doctor/hospital/date/filename/raw text)
        medical_analysis = build_medical_only_analysis(
            lab_results=lab_results,
            sections=sections,
            combined_text=combined_text,
            settings=settings,
            use_ai=use_ai,
        )

        # Keep medical summary synchronized with medical-only analysis
        if lab_results or medical_is_present(combined_text) or medical_analysis.get("has_sufficient_medical_data"):
            summary_en = build_rule_based_summary(
                report_category=report_category,
                lab_results=lab_results,
                term_explanations=term_explanations,
                sections=sections,
                warnings=ocr_out.get("warnings", []),
            )
            if use_ai and settings.get("ollama_enabled", False):
                summary_en = try_ollama_enrichment(
                    raw_text=combined_text,
                    base_summary=summary_en,
                    lab_results=lab_results,
                    ollama_model=settings.get("ollama_model", "llama3.2"),
                )
        else:
            summary_en = {
                "mode": medical_analysis["mode"],
                "mode_label": medical_analysis["mode_label"],
                "overview": medical_analysis["overall_health_assessment"],
                "key_findings": medical_analysis["abnormal_findings"] + medical_analysis["normal_findings"],
                "conclusion_explanation": medical_analysis["doctor_consultation_advice"],
                "preserved_negations": [],
                "preserved_uncertainties": [],
                "report_recommendations": medical_analysis["recommendations"],
                "urgent_notices": [],
                "questions_for_doctor": medical_analysis["recommendations"],
                "warnings": ocr_out.get("warnings", []),
                "disclaimer": medical_analysis["disclaimer"],
            }
        summary_en["medical_analysis"] = medical_analysis
        summary_en["overview"] = medical_analysis["overall_health_assessment"]
        summary_en["report_recommendations"] = medical_analysis["recommendations"]
        summary_en["conclusion_explanation"] = medical_analysis["doctor_consultation_advice"]

        _update_progress(report_id, "preparing_language", 88)
        translations: Dict[str, Any] = {"en": summary_en}
        if language != "en" and language in Config.SUPPORTED_LANGUAGES:
            translations[language] = localize_report_summary(
                lang=language,
                report_category=report_category,
                page_count=len(pages),
                base_summary=summary_en,
                lab_results=lab_results,
                term_explanations=term_explanations,
                allow_external=bool(settings.get("allow_external_translation", False)),
            )

        _update_progress(report_id, "generating_summary", 95)

        db = SessionLocal()
        try:
            rep = db.query(Report).filter(Report.id == report_id).first()
            if not rep:
                return
            rep.page_count = ocr_out["page_count"]
            rep.report_date = report_date
            rep.report_category = report_category
            rep.language = language
            rep.processing_mode = comprehensive.get("ai_status", summary_en.get("mode", "rule_based"))
            rep.raw_text_json = json.dumps({"pages": pages, "warnings": ocr_out.get("warnings", [])})
            rep.extracted_sections_json = json.dumps(sections)
            rep.summary_json = json.dumps(summary_en)
            rep.comprehensive_analysis_json = json.dumps(comprehensive)
            rep.translations_json = json.dumps(translations)
            rep.urgent_notices_json = json.dumps(sections.get("urgent_notices", []))
            rep.status = "completed"
            rep.progress_stage = "completed"
            rep.progress_percent = 100
            rep.error_message = None

            db.query(TestResult).filter(TestResult.report_id == report_id).delete()
            db.query(TermExplanation).filter(TermExplanation.report_id == report_id).delete()

            for r in lab_results:
                db.add(
                    TestResult(
                        report_id=report_id,
                        test_name=r["test_name"],
                        normalized_name=r["normalized_name"],
                        category=r["category"],
                        body_system=r["body_system"],
                        value_raw=r["value_raw"],
                        value_numeric=r["value_numeric"],
                        comparator=r["comparator"],
                        unit=r["unit"],
                        ref_range_raw=r["ref_range_raw"],
                        ref_low=r["ref_low"],
                        ref_high=r["ref_high"],
                        lab_flag=r["lab_flag"],
                        status_label=r["status_label"],
                        direction=r["direction"],
                        needs_verification=r["needs_verification"],
                        ocr_confidence=r["ocr_confidence"],
                        page_number=r["page_number"],
                        bbox_json=json.dumps(r["bbox"]) if r.get("bbox") else None,
                        explanation=r["note"],
                        source_line=r["source_line"],
                    )
                )

            for te in term_explanations:
                db.add(
                    TermExplanation(
                        report_id=report_id,
                        term=te["term"],
                        full_form=te["full_form"],
                        category=te["category"],
                        body_system=te["body_system"],
                        simple_meaning=te["simple_meaning"],
                        purpose=te["purpose"],
                        reported_value=te["reported_value"],
                        reference_range=te["reference_range"],
                        finding_explanation=te["finding_explanation"],
                        negation_preserved=te["negation_preserved"],
                        negation_context=te["negation_context"],
                        page_number=te["page_number"],
                    )
                )

            for p in pages:
                if p.get("image_filename"):
                    p_img = pages_dir / p["image_filename"]
                    if p_img.exists():
                        akey = f"page:{report_id}:{p['page_number']}"
                        existing_a = db.query(StoredAsset).filter(StoredAsset.key == akey).first()
                        if existing_a:
                            existing_a.data = p_img.read_bytes()
                        else:
                            db.add(
                                StoredAsset(
                                    key=akey,
                                    report_id=report_id,
                                    mime_type="image/png",
                                    data=p_img.read_bytes(),
                                )
                            )

            db.commit()
        finally:
            db.close()

    except InterruptedError:
        _update_progress(report_id, "cancelled", 0, status="cancelled")
    except Exception as exc:
        _update_progress(report_id, "error", 100, status="error", error=f"Analysis failed: {exc}")


def medical_is_present(text: str) -> bool:
    t = text.lower()
    return any(
        k in t
        for k in (
            "haemoglobin", "hemoglobin", "platelet", "creatinine", "bilirubin",
            "cholesterol", "triglycerides", "thyroid", "tsh", "hba1c",
            "radiology", "impression:", "ultrasound", "mri ", "ct scan",
        )
    )


def start_analysis_async(report_id: str, language: str = "en", use_ai: bool = True) -> None:
    if Config.SYNC_ANALYSIS:
        run_analysis_pipeline(report_id, language, use_ai)
        return
    t = threading.Thread(
        target=run_analysis_pipeline,
        args=(report_id, language, use_ai),
        daemon=True,
    )
    t.start()
