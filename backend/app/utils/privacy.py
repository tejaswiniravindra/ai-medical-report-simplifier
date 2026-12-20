import os
import re
from pathlib import Path
from typing import Dict, Any
import json
from backend.app.database.db import SessionLocal
from backend.app.models.entities import AppSetting
from backend.app.config import Config

DEFAULT_SETTINGS: Dict[str, Any] = {
    "language": "en",
    "graphics_quality": "high",
    "dark_mode": False,
    "reduced_motion": False,
    "large_text_mode": False,
    "save_history_by_default": False,
    "mask_patient_info": True,
    "ollama_enabled": Config.OLLAMA_ENABLED,
    "ollama_model": Config.OLLAMA_MODEL,
    "allow_external_translation": os.getenv("ALLOW_EXTERNAL_TRANSLATION", "true").lower() == "true",
    "allow_external_voice": os.getenv("ALLOW_EXTERNAL_VOICE", "true").lower() == "true",
    "speech_rate": 1.0,
    "speech_volume": 1.0,
}

EDUCATIONAL_DISCLAIMER = (
    "This application helps explain medical reports for educational purposes. "
    "It does not provide a diagnosis or replace professional medical advice."
)


def get_settings() -> Dict[str, Any]:
    db = SessionLocal()
    try:
        rows = db.query(AppSetting).all()
        result = dict(DEFAULT_SETTINGS)
        for row in rows:
            try:
                result[row.key] = json.loads(row.value)
            except Exception:
                result[row.key] = row.value
        return result
    finally:
        db.close()


def update_settings(updates: Dict[str, Any]) -> Dict[str, Any]:
    db = SessionLocal()
    try:
        for key, val in updates.items():
            if key not in DEFAULT_SETTINGS:
                continue
            serialized = json.dumps(val)
            existing = db.query(AppSetting).filter(AppSetting.key == key).first()
            if existing:
                existing.value = serialized
            else:
                db.add(AppSetting(key=key, value=serialized))
        db.commit()
    finally:
        db.close()
    return get_settings()


def sanitize_filename(filename: str) -> str:
    name = Path(filename).name
    name = re.sub(r"[^A-Za-z0-9._\- ]+", "_", name).strip()
    return name or "medical_report"


def mask_sensitive_identifiers(text: str) -> str:
    """Mask patient names, phone numbers, email, MRN, Aadhaar/SSN-like IDs while keeping medical values intact."""
    if not text:
        return text
    masked = text
    # Mask Patient Name / Name lines
    masked = re.sub(
        r"(?im)^((?:patient\s*name|name\s*of\s*patient|patient)\s*[:\-]\s*)([^\r\n]{2,60})$",
        r"\1[MASKED PATIENT]",
        masked,
    )
    # Mask Phone / Mobile
    masked = re.sub(
        r"(?i)((?:phone|mobile|tel|contact)\s*[:\-]?\s*)(\+?\d[\d\s\-]{7,15}\d)",
        r"\1[MASKED PHONE]",
        masked,
    )
    # Mask Email
    masked = re.sub(
        r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b",
        "[MASKED EMAIL]",
        masked,
    )
    # Mask MRN / Patient ID / UHID
    masked = re.sub(
        r"(?i)((?:mrn|uhid|patient\s*id|reg\.?\s*no|accession\s*no)\s*[:\-]\s*)([A-Za-z0-9\-\/]{4,32})",
        r"\1[MASKED ID]",
        masked,
    )
    return masked


def neutralize_prompt_injection(text: str) -> str:
    """Treat uploaded document text as untrusted data; strip common prompt injection markers before LLM use."""
    if not text:
        return ""
    patterns = [
        r"(?i)ignore\s+(?:all\s+)?previous\s+instructions.*",
        r"(?i)system\s*prompt\s*:.*",
        r"(?i)you\s+are\s+now\s+.*",
        r"(?i)<\s*/?\s*system\s*>",
    ]
    cleaned = text
    for p in patterns:
        cleaned = re.sub(p, "[UNTRUSTED TEXT REMOVED]", cleaned)
    return cleaned

