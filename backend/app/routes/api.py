import json
import shutil
import threading
import uuid
from pathlib import Path
from typing import Dict, Any, List, Optional

from flask import Blueprint, request, jsonify, send_file, Response
from backend.app.config import Config
from backend.app.database.db import SessionLocal
from backend.app.models.entities import Report, TestResult, TermExplanation, StoredAsset
from backend.app.ocr.extractor import validate_uploaded_file, configure_tesseract, SUPPORTED_EXTENSIONS
from backend.app.nlp.parser import classify_result, units_are_compatible
from backend.app.ai_engine.pipeline import start_analysis_async, request_cancel
from backend.app.ai_engine.explainer import (
    check_ollama_status,
    build_rule_based_summary,
    answer_report_question,
)
from backend.app.ai_engine.comprehensive_analyzer import (
    get_ai_provider_status,
    answer_comprehensive_question,
)
from backend.app.ai_engine.spoken_explainer import (
    generate_spoken_explanation_payload,
    SUPPORTED_AUDIO_LANGS,
)
from backend.app.translation.translator import localize_report_summary, translate_free_text
from backend.app.voice.tts import get_system_tts_voices, synthesize_local_speech
from backend.app.medical_dictionary.service import get_dictionary_entries, get_dictionary_categories
from backend.app.report_generator.pdf_exporter import generate_pdf_report, generate_csv_report, generate_xlsx_report
from backend.app.utils.privacy import (
    sanitize_filename,
    get_settings,
    update_settings,
    EDUCATIONAL_DISCLAIMER,
)
from backend.app.utils.sample_generator import generate_all_sample_reports, SAMPLE_DEFINITIONS
from backend.app.routes.auth import get_current_user_from_request

api_bp = Blueprint("api", __name__, url_prefix="/api")

_AUDIO_CACHE: Dict[str, Dict[str, Any]] = {}
_AUDIO_LOCKS: Dict[str, threading.Lock] = {}
_AUDIO_GLOBAL_LOCK = threading.Lock()


def _serialize_result(r: TestResult) -> Dict[str, Any]:
    return {
        "id": r.id,
        "report_id": r.report_id,
        "test_name": r.test_name,
        "normalized_name": r.normalized_name,
        "category": r.category,
        "body_system": r.body_system,
        "value_raw": r.value_raw,
        "value_numeric": r.value_numeric,
        "comparator": r.comparator,
        "unit": r.unit,
        "ref_range_raw": r.ref_range_raw,
        "ref_low": r.ref_low,
        "ref_high": r.ref_high,
        "lab_flag": r.lab_flag,
        "status_label": r.status_label,
        "direction": r.direction,
        "needs_verification": r.needs_verification,
        "ocr_confidence": r.ocr_confidence,
        "user_corrected": r.user_corrected,
        "original_value_raw": r.original_value_raw,
        "page_number": r.page_number,
        "bbox": json.loads(r.bbox_json) if r.bbox_json else None,
        "explanation": r.explanation,
        "source_line": r.source_line,
    }


def _serialize_term(t: TermExplanation) -> Dict[str, Any]:
    return {
        "id": t.id,
        "term": t.term,
        "full_form": t.full_form,
        "category": t.category,
        "body_system": t.body_system,
        "simple_meaning": t.simple_meaning,
        "purpose": t.purpose,
        "reported_value": t.reported_value,
        "reference_range": t.reference_range,
        "finding_explanation": t.finding_explanation,
        "negation_preserved": t.negation_preserved,
        "negation_context": t.negation_context,
        "page_number": t.page_number,
    }


def _create_report_record(
    src_path: Path,
    orig_name: str,
    ext: str,
    mime_type: str = None,
    is_sample: bool = False,
    save_history: bool = False,
    mask_patient: bool = True,
    language: str = "en",
) -> Report:
    report_id = uuid.uuid4().hex[:16]
    report_dir = Config.UPLOAD_DIR / report_id
    pages_dir = report_dir / "pages"
    report_dir.mkdir(parents=True, exist_ok=True)
    pages_dir.mkdir(parents=True, exist_ok=True)

    dest_path = report_dir / f"source.{ext}"
    shutil.copy2(src_path, dest_path)

    ok, err_msg, meta = validate_uploaded_file(dest_path, ext, mime_type=mime_type)
    if not ok:
        shutil.rmtree(report_dir, ignore_errors=True)
        raise ValueError(err_msg or "File validation failed.")

    user = get_current_user_from_request()
    db = SessionLocal()
    try:
        rep = Report(
            id=report_id,
            display_name=orig_name,
            original_filename=orig_name,
            file_type=ext,
            file_size=dest_path.stat().st_size,
            page_count=meta.get("page_count", 1),
            storage_path=str(dest_path),
            pages_dir=str(pages_dir),
            language=language,
            is_saved=save_history,
            is_sample=is_sample,
            mask_patient_info=mask_patient,
            user_id=user.id if user else None,
            status="uploaded",
            progress_stage="uploading_document",
            progress_percent=8,
        )
        db.add(rep)
        db.add(
            StoredAsset(
                key=f"source:{report_id}",
                report_id=report_id,
                mime_type=mime_type or "application/octet-stream",
                data=dest_path.read_bytes(),
            )
        )
        db.commit()
        db.refresh(rep)
        return rep
    finally:
        db.close()


@api_bp.route("/health", methods=["GET"])
def health():
    tess = configure_tesseract()
    settings = get_settings()
    ollama = check_ollama_status(Config.OLLAMA_BASE_URL, settings.get("ollama_model", Config.OLLAMA_MODEL))
    tts = get_system_tts_voices()

    db_ok = False
    db_dialect = "database"
    try:
        db = SessionLocal()
        db.query(Report).count()
        db_dialect = getattr(getattr(db.get_bind(), "dialect", None), "name", "database")
        db_ok = True
        db.close()
    except Exception:
        db_ok = False

    return jsonify(
        {
            "status": "ok",
            "database": f"{db_dialect}_connected" if db_ok else "error",
            "tesseract": tess,
            "ollama": ollama,
            "ai_provider": get_ai_provider_status(settings),
            "voice": tts,
            "supported_extensions": sorted(SUPPORTED_EXTENSIONS),
            "supported_languages": list(Config.SUPPORTED_LANGUAGES),
            "disclaimer": EDUCATIONAL_DISCLAIMER,
        }
    )


@api_bp.route("/samples", methods=["GET"])
def list_samples():
    manifest = generate_all_sample_reports(force=False)
    return jsonify({"samples": manifest})


@api_bp.route("/upload", methods=["POST"])
def upload_report():
    if "file" not in request.files:
        return jsonify({"error": "No file part provided."}), 400
    file = request.files["file"]
    if not file or not file.filename:
        return jsonify({"error": "Please select a medical report file."}), 400

    orig_name = sanitize_filename(file.filename)
    ext = Path(orig_name).suffix.lower().lstrip(".")
    if ext not in SUPPORTED_EXTENSIONS:
        return jsonify(
            {
                "error": (
                    f"Unsupported file format '.{ext}'. Allowed: "
                    "PDF, DOCX, DOC, XLSX, XLS, CSV, TXT, MD, JSON, XML, PPTX, PPT, PNG, JPG, JPEG."
                )
            }
        ), 400

    settings = get_settings()
    save_history = request.form.get("save_history", str(settings["save_history_by_default"])).lower() == "true"
    mask_patient = request.form.get("mask_patient_info", str(settings["mask_patient_info"])).lower() == "true"
    language = request.form.get("language", settings.get("language", "en"))

    Config.TEMP_DIR.mkdir(parents=True, exist_ok=True)
    tmp_path = Config.TEMP_DIR / f"{uuid.uuid4().hex}.{ext}"
    try:
        file.save(str(tmp_path))
        rep = _create_report_record(
            src_path=tmp_path,
            orig_name=orig_name,
            ext=ext,
            mime_type=file.mimetype,
            is_sample=False,
            save_history=save_history,
            mask_patient=mask_patient,
            language=language,
        )
        return jsonify(
            {
                "report_id": rep.id,
                "display_name": rep.display_name,
                "file_type": rep.file_type,
                "file_size": rep.file_size,
                "page_count": rep.page_count,
                "status": rep.status,
            }
        ), 201
    except ValueError as ve:
        return jsonify({"error": str(ve)}), 400
    except Exception as exc:
        return jsonify({"error": f"Upload failed: {exc}"}), 500
    finally:
        if tmp_path.exists():
            tmp_path.unlink(missing_ok=True)


@api_bp.route("/upload-sample", methods=["POST"])
def upload_sample():
    data = request.get_json(silent=True) or {}
    filename = data.get("filename") or "CBC_Report.pdf"
    language = data.get("language", "en")
    save_history = bool(data.get("save_history", False))

    generate_all_sample_reports(force=False)
    sample_path = Config.SAMPLE_REPORTS_DIR / Path(filename).name
    if not sample_path.exists():
        return jsonify({"error": f"Sample report '{filename}' not found."}), 404

    ext = sample_path.suffix.lower().lstrip(".")
    try:
        rep = _create_report_record(
            src_path=sample_path,
            orig_name=sample_path.name,
            ext=ext,
            is_sample=True,
            save_history=save_history,
            mask_patient=False,
            language=language,
        )
        start_analysis_async(rep.id, language=language, use_ai=True)
        return jsonify(
            {
                "report_id": rep.id,
                "display_name": rep.display_name,
                "file_type": rep.file_type,
                "file_size": rep.file_size,
                "page_count": rep.page_count,
                "status": "processing",
            }
        ), 201
    except Exception as exc:
        return jsonify({"error": f"Could not load sample report: {exc}"}), 500


def _authorize_report(rep: Optional[Report], current_user_id: Optional[str]):
    if not rep:
        return jsonify({"error": "Report not found."}), 404
    if rep.user_id:
        if not current_user_id:
            return jsonify({"error": "Authentication required to access this private report."}), 401
        if rep.user_id != current_user_id:
            return jsonify({"error": "Access denied: this report belongs to another user account."}), 403
    return None


@api_bp.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    report_id = data.get("report_id")
    if not report_id:
        return jsonify({"error": "report_id is required."}), 400
    language = data.get("language", "en")
    use_ai = bool(data.get("use_ai", True))
    user = get_current_user_from_request()
    uid = user.id if user else None

    db = SessionLocal()
    try:
        rep = db.query(Report).filter(Report.id == report_id).first()
        auth_err = _authorize_report(rep, uid)
        if auth_err:
            return auth_err
        if "save_history" in data:
            rep.is_saved = bool(data["save_history"])
        rep.status = "processing"
        rep.progress_stage = "reading_pages"
        rep.progress_percent = 10
        rep.error_message = None
        db.commit()
    finally:
        db.close()

    start_analysis_async(report_id, language=language, use_ai=use_ai)
    return jsonify({"report_id": report_id, "status": "processing"})


@api_bp.route("/status/<report_id>", methods=["GET"])
def status(report_id: str):
    user = get_current_user_from_request()
    uid = user.id if user else None
    db = SessionLocal()
    try:
        rep = db.query(Report).filter(Report.id == report_id).first()
        auth_err = _authorize_report(rep, uid)
        if auth_err:
            return auth_err
        return jsonify(
            {
                "report_id": rep.id,
                "status": rep.status,
                "progress_stage": rep.progress_stage,
                "progress_percent": rep.progress_percent,
                "page_count": rep.page_count,
                "error_message": rep.error_message,
                "processing_mode": rep.processing_mode,
            }
        )
    finally:
        db.close()


@api_bp.route("/cancel/<report_id>", methods=["POST"])
def cancel(report_id: str):
    user = get_current_user_from_request()
    uid = user.id if user else None
    db = SessionLocal()
    try:
        rep = db.query(Report).filter(Report.id == report_id).first()
        auth_err = _authorize_report(rep, uid)
        if auth_err:
            return auth_err
    finally:
        db.close()
    request_cancel(report_id)
    return jsonify({"report_id": report_id, "status": "cancelling"})


@api_bp.route("/report/<report_id>", methods=["GET"])
def get_report(report_id: str):
    user = get_current_user_from_request()
    uid = user.id if user else None
    db = SessionLocal()
    try:
        rep = db.query(Report).filter(Report.id == report_id).first()
        auth_err = _authorize_report(rep, uid)
        if auth_err:
            return auth_err
        raw_data = json.loads(rep.raw_text_json) if rep.raw_text_json else {"pages": [], "warnings": []}
        sections = json.loads(rep.extracted_sections_json) if rep.extracted_sections_json else {}
        urgent = json.loads(rep.urgent_notices_json) if rep.urgent_notices_json else []
        comprehensive = json.loads(rep.comprehensive_analysis_json) if rep.comprehensive_analysis_json else None
        results = [_serialize_result(r) for r in rep.test_results]
        terms = [_serialize_term(t) for t in rep.term_explanations]

        pages_meta = []
        for p in raw_data.get("pages", []):
            pages_meta.append(
                {
                    "page_number": p["page_number"],
                    "label": p.get("label") or f"Page {p['page_number']}",
                    "width": p.get("width", 1200),
                    "height": p.get("height", 1600),
                    "image_url": f"/api/report/{rep.id}/page/{p['page_number']}" if p.get("image_filename") else None,
                    "text": p.get("text", ""),
                    "lines": p.get("lines", []),
                    "used_ocr": p.get("used_ocr", False),
                    "avg_confidence": p.get("avg_confidence", 99.0),
                    "uncertain_tokens": p.get("uncertain_tokens", []),
                }
            )

        return jsonify(
            {
                "id": rep.id,
                "display_name": rep.display_name,
                "original_filename": rep.original_filename,
                "file_type": rep.file_type,
                "file_size": rep.file_size,
                "page_count": rep.page_count,
                "report_date": rep.report_date,
                "report_category": rep.report_category,
                "language": rep.language,
                "is_saved": rep.is_saved,
                "is_sample": rep.is_sample,
                "status": rep.status,
                "processing_mode": rep.processing_mode,
                "created_at": rep.created_at.isoformat(),
                "pages": pages_meta,
                "warnings": raw_data.get("warnings", []),
                "sections": sections,
                "urgent_notices": urgent,
                "results": results,
                "terms": terms,
                "comprehensive_analysis": comprehensive,
                "disclaimer": EDUCATIONAL_DISCLAIMER,
            }
        )
    finally:
        db.close()


@api_bp.route("/report/<report_id>/page/<int:page_num>", methods=["GET"])
def get_report_page_image(report_id: str, page_num: int):
    user = get_current_user_from_request()
    uid = user.id if user else None
    db = SessionLocal()
    try:
        rep = db.query(Report).filter(Report.id == report_id).first()
        auth_err = _authorize_report(rep, uid)
        if auth_err:
            return auth_err
        if not rep.pages_dir:
            return jsonify({"error": "Page not found."}), 404
        img_path = Path(rep.pages_dir) / f"page_{page_num}.png"
        if img_path.exists():
            return send_file(str(img_path), mimetype="image/png")
        asset = db.query(StoredAsset).filter(StoredAsset.key == f"page:{report_id}:{page_num}").first()
        if asset and asset.data:
            return Response(asset.data, mimetype=asset.mime_type or "image/png")
        return jsonify({"error": "Rendered page image not found."}), 404
    finally:
        db.close()


@api_bp.route("/results/<report_id>", methods=["GET"])
def get_results(report_id: str):
    user = get_current_user_from_request()
    uid = user.id if user else None
    db = SessionLocal()
    try:
        rep = db.query(Report).filter(Report.id == report_id).first()
        auth_err = _authorize_report(rep, uid)
        if auth_err:
            return auth_err
        results = [_serialize_result(r) for r in rep.test_results]
        counts = {
            "total": len(results),
            "within": sum(1 for r in results if r["status_label"] == "GREEN"),
            "above": sum(1 for r in results if r["direction"] == "above"),
            "below": sum(1 for r in results if r["direction"] == "below"),
            "critical": sum(1 for r in results if r["status_label"] == "RED"),
            "verify": sum(1 for r in results if r["needs_verification"]),
            "pages": rep.page_count,
            "terms": len(rep.term_explanations),
        }
        return jsonify({"report_id": rep.id, "counts": counts, "results": results})
    finally:
        db.close()


@api_bp.route("/corrections/<report_id>", methods=["POST"])
def apply_corrections(report_id: str):
    data = request.get_json(silent=True) or {}
    corrections = data.get("corrections", [])
    if not isinstance(corrections, list):
        return jsonify({"error": "corrections must be a list."}), 400

    user = get_current_user_from_request()
    uid = user.id if user else None
    db = SessionLocal()
    try:
        rep = db.query(Report).filter(Report.id == report_id).first()
        auth_err = _authorize_report(rep, uid)
        if auth_err:
            return auth_err

        results_map = {r.id: r for r in rep.test_results}
        for corr in corrections:
            rid = corr.get("id")
            if rid not in results_map:
                continue
            row = results_map[rid]
            if not row.user_corrected:
                row.original_value_raw = row.value_raw
            if "value_raw" in corr and str(corr["value_raw"]).strip():
                row.value_raw = str(corr["value_raw"]).strip()
                try:
                    row.value_numeric = float(row.value_raw.replace(",", "").lstrip("<>=").strip())
                except ValueError:
                    row.value_numeric = None
            if "unit" in corr:
                row.unit = (corr["unit"] or "").strip() or None
            if "ref_range_raw" in corr:
                row.ref_range_raw = (corr["ref_range_raw"] or "").strip() or None
            if "test_name" in corr and str(corr["test_name"]).strip():
                row.test_name = str(corr["test_name"]).strip()

            status_label, direction, ref_low, ref_high, note = classify_result(
                value_raw=row.value_raw,
                value_num=row.value_numeric,
                comparator=row.comparator,
                unit=row.unit,
                ref_raw=row.ref_range_raw,
                lab_flag=row.lab_flag,
            )
            row.status_label = status_label
            row.direction = direction
            row.ref_low = ref_low
            row.ref_high = ref_high
            row.explanation = note
            row.needs_verification = False
            row.user_corrected = True

        # Rebuild summary after user corrections
        serialized_results = [_serialize_result(r) for r in rep.test_results]
        for sr in serialized_results:
            sr["note"] = sr.get("explanation") or ""
        serialized_terms = [_serialize_term(t) for t in rep.term_explanations]
        sections = json.loads(rep.extracted_sections_json) if rep.extracted_sections_json else {}
        raw_data = json.loads(rep.raw_text_json) if rep.raw_text_json else {}

        new_summary = build_rule_based_summary(
            report_category=rep.report_category or "Laboratory Report",
            lab_results=serialized_results,
            term_explanations=serialized_terms,
            sections=sections,
            warnings=raw_data.get("warnings", []),
        )
        rep.summary_json = json.dumps(new_summary)
        rep.translations_json = json.dumps({"en": new_summary})
        db.commit()
        return jsonify({"status": "updated", "results": serialized_results, "summary": new_summary})
    finally:
        db.close()


@api_bp.route("/summary/<report_id>", methods=["GET"])
def get_summary(report_id: str):
    lang = request.args.get("lang", "en").lower()
    if lang not in Config.SUPPORTED_LANGUAGES:
        lang = "en"

    settings = get_settings()
    user = get_current_user_from_request()
    uid = user.id if user else None
    db = SessionLocal()
    try:
        rep = db.query(Report).filter(Report.id == report_id).first()
        auth_err = _authorize_report(rep, uid)
        if auth_err:
            return auth_err
        base_summary = json.loads(rep.summary_json) if rep.summary_json else {}
        translations = json.loads(rep.translations_json) if rep.translations_json else {}

        if lang in translations:
            cached_summary = translations[lang]
            if not cached_summary.get("medical_analysis"):
                from backend.app.ai_engine.medical_analyzer import build_medical_only_analysis
                raw_data = json.loads(rep.raw_text_json) if rep.raw_text_json else {"pages": []}
                sections = json.loads(rep.extracted_sections_json) if rep.extracted_sections_json else {}
                combined_text = "\n\n".join(p.get("text") or "" for p in raw_data.get("pages", []))
                cached_summary["medical_analysis"] = build_medical_only_analysis(
                    lab_results=[_serialize_result(r) for r in rep.test_results],
                    sections=sections,
                    combined_text=combined_text,
                    settings=settings,
                    use_ai=False,
                )
            return jsonify(cached_summary)

        serialized_results = [_serialize_result(r) for r in rep.test_results]
        serialized_terms = [_serialize_term(t) for t in rep.term_explanations]
        localized = localize_report_summary(
            lang=lang,
            report_category=rep.report_category or "Laboratory Report",
            page_count=rep.page_count,
            base_summary=base_summary,
            lab_results=serialized_results,
            term_explanations=serialized_terms,
            allow_external=bool(settings.get("allow_external_translation", False)),
        )
        translations[lang] = localized
        rep.translations_json = json.dumps(translations)
        db.commit()
        return jsonify(localized)
    finally:
        db.close()


@api_bp.route("/translate", methods=["POST"])
def translate_endpoint():
    data = request.get_json(silent=True) or {}
    target_lang = str(data.get("target_lang", "en")).lower()
    if target_lang not in Config.SUPPORTED_LANGUAGES:
        return jsonify({"error": f"Supported languages: {', '.join(Config.SUPPORTED_LANGUAGES)}."}), 400

    report_id = data.get("report_id")
    settings = get_settings()
    allow_ext = bool(settings.get("allow_external_translation", False))

    if report_id:
        user = get_current_user_from_request()
        uid = user.id if user else None
        db = SessionLocal()
        try:
            rep = db.query(Report).filter(Report.id == report_id).first()
            auth_err = _authorize_report(rep, uid)
            if auth_err:
                return auth_err
            base_summary = json.loads(rep.summary_json) if rep.summary_json else {}
            serialized_results = [_serialize_result(r) for r in rep.test_results]
            serialized_terms = [_serialize_term(t) for t in rep.term_explanations]
            localized = localize_report_summary(
                lang=target_lang,
                report_category=rep.report_category or "Laboratory Report",
                page_count=rep.page_count,
                base_summary=base_summary,
                lab_results=serialized_results,
                term_explanations=serialized_terms,
                allow_external=allow_ext,
            )
            translations = json.loads(rep.translations_json) if rep.translations_json else {}
            translations[target_lang] = localized
            rep.translations_json = json.dumps(translations)
            rep.language = target_lang
            db.commit()
            return jsonify(localized)
        finally:
            db.close()

    text = data.get("text", "")
    return jsonify(translate_free_text(text, target_lang, allow_external=allow_ext))


def _safe_json_loads(raw: Optional[str], default: Any):
    if not raw:
        return default
    try:
        return json.loads(raw)
    except Exception:
        return default


@api_bp.route("/report/<report_id>/translate-medical", methods=["POST"])
def translate_medical_report_endpoint(report_id: str):
    """
    Translate the complete medical-only analysis report (all 6 sections, vitals,
    lab explanations, medical term meanings, and urgent notices) into any of the
    10 supported languages while strictly preserving numeric values, units, and status codes.
    """
    from backend.app.ai_engine.medical_analyzer import build_medical_only_analysis
    from backend.app.ai_engine.medical_translator import translate_full_medical_report

    data = request.get_json(silent=True) or {}
    lang = str(data.get("lang", "en")).lower().strip()
    if lang not in SUPPORTED_AUDIO_LANGS:
        return jsonify(
            {"error": f"Unsupported language '{lang}'. Supported: {', '.join(SUPPORTED_AUDIO_LANGS)}."}
        ), 400

    settings = get_settings()
    user = get_current_user_from_request()
    uid = user.id if user else None
    db = SessionLocal()
    try:
        rep = db.query(Report).filter(Report.id == report_id).first()
        auth_err = _authorize_report(rep, uid)
        if auth_err:
            return auth_err

        raw_data = _safe_json_loads(rep.raw_text_json, {"pages": []})
        sections = _safe_json_loads(rep.extracted_sections_json, {})
        urgent = _safe_json_loads(rep.urgent_notices_json, [])
        base_summary = _safe_json_loads(rep.summary_json, {})
        translations = _safe_json_loads(rep.translations_json, {})
        lab_results = [_serialize_result(r) for r in rep.test_results]
        terms = [_serialize_term(t) for t in rep.term_explanations]

        cache_slot = f"medical_full:{lang}"
        if lang != "en" and cache_slot in translations and isinstance(translations[cache_slot], dict):
            cached_payload = dict(translations[cache_slot])
            cached_payload["cached"] = True
            return jsonify(cached_payload)

        med_en = base_summary.get("medical_analysis")
        if not isinstance(med_en, dict) or not med_en.get("overall_health_assessment"):
            combined_text = "\n\n".join(p.get("text") or "" for p in raw_data.get("pages", []))
            med_en = build_medical_only_analysis(
                lab_results=lab_results,
                sections=sections,
                combined_text=combined_text,
                settings=settings,
                use_ai=False,
            )

        payload = translate_full_medical_report(
            medical_analysis=med_en,
            lab_results=lab_results,
            terms=terms,
            urgent_notices=urgent,
            target_lang=lang,
        )

        if lang != "en" and payload.get("engine") != "unknown":
            translations[cache_slot] = payload
            rep.translations_json = json.dumps(translations)
            db.commit()

        return jsonify(payload)
    except ValueError as ve:
        return jsonify({"error": str(ve)}), 400
    except Exception as exc:
        return jsonify({"error": f"Translation failed: {type(exc).__name__}. Please retry."}), 502
    finally:
        db.close()


@api_bp.route("/report/<report_id>/audio-explanation", methods=["POST"])
def generate_report_audio_explanation(report_id: str):
    """
    Generate a report-based spoken audio explanation in English, Kannada, Hindi, or Telugu.
    Never modifies or translates the written English report, and never returns unhandled 500 HTML.
    """
    try:
        data = request.get_json(silent=True) or {}
        lang = str(data.get("lang", "en")).lower().strip()
        if lang not in SUPPORTED_AUDIO_LANGS:
            return jsonify(
                {
                    "audio_available": False,
                    "error": f"Unsupported audio language '{lang}'. Supported: {', '.join(SUPPORTED_AUDIO_LANGS)}.",
                }
            ), 400

        try:
            rate = float(data.get("rate", 0.96))
        except (TypeError, ValueError):
            rate = 0.96
        rate = max(0.7, min(1.3, rate))

        try:
            volume = float(data.get("volume", 1.0))
        except (TypeError, ValueError):
            volume = 1.0
        volume = max(0.0, min(1.0, volume))

        voice_id = data.get("voice_id")
        settings = get_settings()

        cache_key = f"{report_id}:{lang}:{round(rate, 2)}:{voice_id or ''}"
        with _AUDIO_GLOBAL_LOCK:
            lock = _AUDIO_LOCKS.setdefault(cache_key, threading.Lock())

        with lock:
            cached = _AUDIO_CACHE.get(cache_key)
            if cached and cached.get("audio_url"):
                fname = cached["audio_url"].split("/")[-1]
                if (Config.OUTPUT_DIR / "audio" / fname).exists():
                    return jsonify(cached)

            user = get_current_user_from_request()
            uid = user.id if user else None
            db = SessionLocal()
            try:
                rep = db.query(Report).filter(Report.id == report_id).first()
                auth_err = _authorize_report(rep, uid)
                if auth_err:
                    resp, code = auth_err
                    err_data = resp.get_json() or {"error": "Access denied."}
                    err_data["audio_available"] = False
                    return jsonify(err_data), code
                if rep.status != "completed":
                    return jsonify(
                        {
                            "audio_available": False,
                            "error": "Report analysis is not completed yet. Please wait for analysis to finish and retry.",
                        }
                    ), 409

                raw_data = _safe_json_loads(rep.raw_text_json, {"pages": []})
                sections = _safe_json_loads(rep.extracted_sections_json, {})
                urgent = _safe_json_loads(rep.urgent_notices_json, [])
                comp = _safe_json_loads(rep.comprehensive_analysis_json, {})
                lab_results = [_serialize_result(r) for r in rep.test_results]
                terms = [_serialize_term(t) for t in rep.term_explanations]
                report_ctx = {
                    "id": rep.id,
                    "display_name": rep.display_name,
                    "report_category": rep.report_category,
                    "report_date": rep.report_date,
                    "page_count": rep.page_count,
                    "pages": raw_data.get("pages", []),
                    "sections": sections,
                    "urgent_notices": urgent,
                    "comprehensive_analysis": comp,
                    "results": lab_results,
                    "terms": terms,
                }
            finally:
                db.close()

            script_res = generate_spoken_explanation_payload(report_ctx, audio_lang=lang, settings=settings)
            if not script_res.get("success") or not (script_res.get("spoken_text") or "").strip():
                msg = script_res.get("error") or "Could not prepare spoken explanation from this report."
                return jsonify(
                    {
                        "audio_available": False,
                        "audio_lang": lang,
                        "error": msg,
                        "reason": msg,
                        "insufficient_for_50s": script_res.get("insufficient_for_50s", False),
                        "insufficiency_note": script_res.get("insufficiency_note"),
                    }
                ), 502

            tts_res = synthesize_local_speech(
                text=script_res["spoken_text"],
                lang=lang,
                rate=rate,
                volume=volume,
                voice_id=voice_id,
                allow_external=True,
            )
            if not tts_res.get("audio_available"):
                msg = tts_res.get("reason") or "Text-to-speech generation failed. Please retry."
                return jsonify(
                    {
                        "audio_available": False,
                        "audio_lang": lang,
                        "spoken_text": script_res["spoken_text"],
                        "error": msg,
                        "reason": msg,
                        "insufficient_for_50s": script_res.get("insufficient_for_50s", False),
                        "insufficiency_note": script_res.get("insufficiency_note"),
                    }
                ), 502

            audio_fname = (tts_res.get("filename") or "").strip()
            if audio_fname:
                ap = Config.OUTPUT_DIR / "audio" / sanitize_filename(audio_fname)
                if ap.exists():
                    db_asset = SessionLocal()
                    try:
                        akey = f"audio:{sanitize_filename(audio_fname)}"
                        mime = "audio/mpeg" if audio_fname.lower().endswith(".mp3") else "audio/wav"
                        if not db_asset.query(StoredAsset).filter(StoredAsset.key == akey).first():
                            db_asset.add(
                                StoredAsset(
                                    key=akey,
                                    report_id=report_id,
                                    mime_type=mime,
                                    data=ap.read_bytes(),
                                )
                            )
                            db_asset.commit()
                    except Exception:
                        db_asset.rollback()
                    finally:
                        db_asset.close()

            payload = {
                "audio_available": True,
                "audio_lang": lang,
                "language_code": tts_res.get("language"),
                "voice_name": tts_res.get("voice_name"),
                "provider": tts_res.get("provider"),
                "audio_url": tts_res.get("audio_url"),
                "duration_seconds": tts_res.get("duration_seconds") or script_res.get("estimated_seconds"),
                "spoken_text": script_res["spoken_text"],
                "word_count": script_res["word_count"],
                "insufficient_for_50s": script_res.get("insufficient_for_50s", False),
                "insufficiency_note": script_res.get("insufficiency_note"),
                "translation_engine": script_res.get("translation_engine"),
            }
            _AUDIO_CACHE[cache_key] = payload
            return jsonify(payload)
    except Exception as exc:
        return jsonify(
            {
                "audio_available": False,
                "error": f"Audio generation encountered a server error: {type(exc).__name__}. Please click Retry Audio.",
                "reason": str(exc),
            }
        ), 502


@api_bp.route("/voice/status", methods=["GET"])
def voice_status():
    settings = get_settings()
    return jsonify(get_system_tts_voices(allow_external=bool(settings.get("allow_external_voice", False))))


@api_bp.route("/voice", methods=["POST"])
def voice_synthesize():
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    lang = data.get("lang", "en")
    rate = float(data.get("rate", 1.0))
    volume = float(data.get("volume", 1.0))
    voice_id = data.get("voice_id")

    if not text:
        return jsonify({"error": "Text is required for voice playback."}), 400

    settings = get_settings()
    allow_ext = bool(data.get("allow_external", settings.get("allow_external_voice", False)))
    res = synthesize_local_speech(
        text=text[:4000],
        lang=lang,
        rate=rate,
        volume=volume,
        voice_id=voice_id,
        allow_external=allow_ext,
    )
    return jsonify(res)


@api_bp.route("/voice/audio/<filename>", methods=["GET"])
def serve_voice_audio(filename: str):
    safe = sanitize_filename(filename)
    path = Config.OUTPUT_DIR / "audio" / safe
    mime = "audio/mpeg" if safe.lower().endswith(".mp3") else "audio/wav"
    if path.exists():
        return send_file(str(path), mimetype=mime)
    db = SessionLocal()
    try:
        asset = db.query(StoredAsset).filter(StoredAsset.key == f"audio:{safe}").first()
        if asset and asset.data:
            return Response(asset.data, mimetype=asset.mime_type or mime)
    finally:
        db.close()
    return jsonify({"error": "Audio file not found."}), 404


@api_bp.route("/ask", methods=["POST"])
def ask_report():
    data = request.get_json(silent=True) or {}
    report_id = data.get("report_id")
    question = data.get("question", "")
    lang = data.get("lang", "en")

    if not report_id:
        return jsonify({"error": "report_id is required."}), 400

    settings = get_settings()
    user = get_current_user_from_request()
    uid = user.id if user else None
    db = SessionLocal()
    try:
        rep = db.query(Report).filter(Report.id == report_id).first()
        auth_err = _authorize_report(rep, uid)
        if auth_err:
            return auth_err
        raw_data = json.loads(rep.raw_text_json) if rep.raw_text_json else {"pages": []}
        summary = json.loads(rep.summary_json) if rep.summary_json else {}
        comprehensive = json.loads(rep.comprehensive_analysis_json) if rep.comprehensive_analysis_json else None
        lab_results = [_serialize_result(r) for r in rep.test_results]
        for r in lab_results:
            r["note"] = r.get("explanation") or ""
        terms = [_serialize_term(t) for t in rep.term_explanations]
    finally:
        db.close()

    if lab_results:
        resp = answer_report_question(
            question=question,
            report_data=raw_data,
            lab_results=lab_results,
            term_explanations=terms,
            summary=summary,
            lang=lang,
            use_ollama=bool(settings.get("ollama_enabled", False)),
            ollama_model=settings.get("ollama_model", Config.OLLAMA_MODEL),
        )
    elif comprehensive:
        resp = answer_comprehensive_question(
            question=question,
            pages=raw_data.get("pages", []),
            analysis=comprehensive,
            settings=settings,
        )
        resp["disclaimer"] = EDUCATIONAL_DISCLAIMER
    else:
        resp = answer_report_question(
            question=question,
            report_data=raw_data,
            lab_results=[],
            term_explanations=terms,
            summary=summary,
            lang=lang,
            use_ollama=bool(settings.get("ollama_enabled", False)),
            ollama_model=settings.get("ollama_model", Config.OLLAMA_MODEL),
        )
    return jsonify(resp)


@api_bp.route("/compare", methods=["POST"])
def compare_reports():
    data = request.get_json(silent=True) or {}
    report_ids = data.get("report_ids", [])
    if not isinstance(report_ids, list) or len(report_ids) < 2:
        return jsonify({"error": "Select at least two reports to compare."}), 400

    user = get_current_user_from_request()
    uid = user.id if user else None
    db = SessionLocal()
    try:
        reports = db.query(Report).filter(Report.id.in_(report_ids)).all()
        if len(reports) < 2:
            return jsonify({"error": "One or more selected reports were not found."}), 404
        for rep in reports:
            auth_err = _authorize_report(rep, uid)
            if auth_err:
                return auth_err

        reports_sorted = sorted(reports, key=lambda r: r.report_date or r.created_at.isoformat())
        by_test: Dict[str, List[Dict[str, Any]]] = {}
        report_summaries = []

        for rep in reports_sorted:
            report_summaries.append(
                {
                    "id": rep.id,
                    "display_name": rep.display_name,
                    "report_date": rep.report_date or rep.created_at.strftime("%Y-%m-%d"),
                    "category": rep.report_category,
                }
            )
            for res in rep.test_results:
                key = (res.normalized_name or res.test_name).strip()
                by_test.setdefault(key, []).append(
                    {
                        "report_id": rep.id,
                        "report_name": rep.display_name,
                        "date": rep.report_date or rep.created_at.strftime("%Y-%m-%d"),
                        "test_name": res.test_name,
                        "value_raw": res.value_raw,
                        "value_numeric": res.value_numeric,
                        "unit": res.unit,
                        "ref_range_raw": res.ref_range_raw,
                        "status_label": res.status_label,
                        "page_number": res.page_number,
                    }
                )

        comparisons = []
        for test_name, entries in by_test.items():
            if len(entries) < 2:
                continue
            prev, curr = entries[-2], entries[-1]
            compatible = units_are_compatible(prev["unit"], curr["unit"])
            diff = None
            unit_mismatch_note = None
            if not compatible:
                unit_mismatch_note = (
                    f"Units differ ({prev['unit'] or 'none'} vs {curr['unit'] or 'none'}); "
                    "cannot compare numerically without validated conversion."
                )
            elif prev["value_numeric"] is not None and curr["value_numeric"] is not None:
                diff = round(curr["value_numeric"] - prev["value_numeric"], 4)

            comparisons.append(
                {
                    "test_name": test_name,
                    "previous": prev,
                    "current": curr,
                    "timeline": entries,
                    "compatible_units": compatible,
                    "numerical_difference": diff,
                    "unit_mismatch_note": unit_mismatch_note,
                }
            )

        return jsonify({"reports": report_summaries, "comparisons": comparisons})
    finally:
        db.close()


@api_bp.route("/dictionary", methods=["GET"])
def dictionary():
    q = request.args.get("q", "")
    cat = request.args.get("category", "")
    letter = request.args.get("letter", "")
    lang = request.args.get("lang", "en")
    entries = get_dictionary_entries(query=q, category=cat, letter=letter, lang=lang)
    return jsonify(
        {
            "total": len(entries),
            "categories": get_dictionary_categories(),
            "entries": entries,
        }
    )


@api_bp.route("/history", methods=["GET", "DELETE"])
def history():
    user = get_current_user_from_request()
    uid = user.id if user else None
    db = SessionLocal()
    try:
        if request.method == "DELETE":
            if uid:
                all_reps = db.query(Report).filter(Report.user_id == uid).all()
            else:
                all_reps = db.query(Report).filter(Report.user_id.is_(None), Report.is_sample.is_(False)).all()
            for rep in all_reps:
                if rep.storage_path:
                    shutil.rmtree(Path(rep.storage_path).parent, ignore_errors=True)
                db.delete(rep)
            db.commit()
            return jsonify({"status": "cleared"})

        q = (request.args.get("q") or "").strip().lower()
        include_session = request.args.get("include_session", "true").lower() == "true"
        include_samples = request.args.get("include_samples", "true").lower() == "true"
        query = db.query(Report)
        if uid:
            if include_samples:
                query = query.filter((Report.user_id == uid) | (Report.is_sample.is_(True)))
            else:
                query = query.filter(Report.user_id == uid)
        else:
            if include_samples:
                query = query.filter((Report.user_id.is_(None)) | (Report.is_sample.is_(True)))
            else:
                query = query.filter(Report.user_id.is_(None))
        rows = query.order_by(Report.created_at.desc()).all()
        items = []
        user_rows = [r for r in rows if not r.is_sample]
        for rep in rows:
            if not include_samples and rep.is_sample:
                continue
            if not include_session and not rep.is_saved:
                continue
            if q and q not in (rep.display_name or "").lower() and q not in (rep.report_category or "").lower():
                continue
            items.append(
                {
                    "id": rep.id,
                    "display_name": rep.display_name,
                    "original_filename": rep.original_filename,
                    "file_type": rep.file_type,
                    "file_size": rep.file_size,
                    "page_count": rep.page_count,
                    "report_date": rep.report_date,
                    "report_category": rep.report_category,
                    "language": rep.language,
                    "is_saved": rep.is_saved,
                    "is_sample": rep.is_sample,
                    "status": rep.status,
                    "test_count": len(rep.test_results),
                    "created_at": rep.created_at.isoformat(),
                }
            )
        stats = {
            "total_uploaded": len(user_rows),
            "total_analysed": sum(1 for r in user_rows if r.status == "completed"),
            "processing_count": sum(1 for r in user_rows if r.status in ("uploaded", "processing")),
            "error_count": sum(1 for r in user_rows if r.status == "error"),
            "latest_status": user_rows[0].status if user_rows else "idle",
            "latest_report_id": next((r.id for r in user_rows if r.status == "completed"), None),
        }
        return jsonify({"reports": items, "stats": stats})
    finally:
        db.close()


@api_bp.route("/history/<report_id>", methods=["PATCH", "DELETE"])
def history_item(report_id: str):
    user = get_current_user_from_request()
    uid = user.id if user else None
    db = SessionLocal()
    try:
        rep = db.query(Report).filter(Report.id == report_id).first()
        auth_err = _authorize_report(rep, uid)
        if auth_err:
            return auth_err

        if request.method == "DELETE":
            if rep.storage_path:
                shutil.rmtree(Path(rep.storage_path).parent, ignore_errors=True)
            # Remove generated output PDFs
            for pdf_file in Config.OUTPUT_DIR.glob(f"{report_id}_*.pdf"):
                pdf_file.unlink(missing_ok=True)
            db.delete(rep)
            db.commit()
            return jsonify({"status": "deleted", "report_id": report_id})

        data = request.get_json(silent=True) or {}
        if "display_name" in data and str(data["display_name"]).strip():
            rep.display_name = str(data["display_name"]).strip()
        if "is_saved" in data:
            rep.is_saved = bool(data["is_saved"])
        db.commit()
        return jsonify({"status": "updated", "id": rep.id, "display_name": rep.display_name, "is_saved": rep.is_saved})
    finally:
        db.close()


@api_bp.route("/download/<report_id>", methods=["GET"])
def download_report(report_id: str):
    fmt = request.args.get("format", "pdf").lower()
    lang = request.args.get("lang", "en").lower()
    if lang not in Config.SUPPORTED_LANGUAGES:
        lang = "en"

    settings = get_settings()
    user = get_current_user_from_request()
    uid = user.id if user else None
    db = SessionLocal()
    try:
        rep = db.query(Report).filter(Report.id == report_id).first()
        auth_err = _authorize_report(rep, uid)
        if auth_err:
            return auth_err

        results = [_serialize_result(r) for r in rep.test_results]
        terms = [_serialize_term(t) for t in rep.term_explanations]
        comprehensive = json.loads(rep.comprehensive_analysis_json) if rep.comprehensive_analysis_json else None

        if fmt == "csv":
            csv_content = generate_csv_report(results, comprehensive=comprehensive)
            return Response(
                csv_content,
                mimetype="text/csv",
                headers={
                    "Content-Disposition": f'attachment; filename="AMRS_{Path(rep.display_name).stem}_results.csv"'
                },
            )

        if fmt == "xlsx":
            xlsx_path = Config.OUTPUT_DIR / f"{report_id}.xlsx"
            generate_xlsx_report(
                report_meta={"display_name": rep.display_name, "report_category": rep.report_category},
                lab_results=results,
                comprehensive=comprehensive or {},
                out_path=xlsx_path,
            )
            return send_file(
                str(xlsx_path),
                mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                as_attachment=True,
                download_name=f"AMRS_{Path(rep.display_name).stem}_analysis.xlsx",
            )

        base_summary = json.loads(rep.summary_json) if rep.summary_json else {}
        summary = localize_report_summary(
            lang=lang,
            report_category=rep.report_category or "Laboratory Report",
            page_count=rep.page_count,
            base_summary=base_summary,
            lab_results=results,
            term_explanations=terms,
            allow_external=bool(settings.get("allow_external_translation", False)),
        )

        out_path = Config.OUTPUT_DIR / f"{report_id}_{lang}.pdf"
        generate_pdf_report(
            report_meta={"display_name": rep.display_name, "report_date": rep.report_date},
            summary=summary,
            lab_results=results,
            term_explanations=terms,
            lang=lang,
            out_path=out_path,
            comprehensive=comprehensive,
        )
        inline = request.args.get("inline", "false").lower() == "true"
        return send_file(
            str(out_path),
            mimetype="application/pdf",
            as_attachment=not inline,
            download_name=f"AMRS_{Path(rep.display_name).stem}_{lang}.pdf",
        )
    finally:
        db.close()


@api_bp.route("/settings", methods=["GET", "PUT"])
def settings_endpoint():
    if request.method == "GET":
        return jsonify(get_settings())
    data = request.get_json(silent=True) or {}
    return jsonify(update_settings(data))

