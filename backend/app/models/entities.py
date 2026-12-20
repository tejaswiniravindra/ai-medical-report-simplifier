from datetime import datetime, timezone
from sqlalchemy import (
    Column,
    String,
    Integer,
    Float,
    Boolean,
    Text,
    LargeBinary,
    DateTime,
    ForeignKey,
)
from sqlalchemy.orm import relationship
from backend.app.database.db import Base


def utcnow():
    return datetime.now(timezone.utc)


class Report(Base):
    __tablename__ = "reports"

    id = Column(String(64), primary_key=True)
    display_name = Column(String(255), nullable=False)
    original_filename = Column(String(255), nullable=False)
    file_type = Column(String(32), nullable=False)  # pdf, jpg, jpeg, png
    file_size = Column(Integer, nullable=False, default=0)
    page_count = Column(Integer, nullable=False, default=1)
    storage_path = Column(String(512), nullable=False)
    pages_dir = Column(String(512), nullable=True)

    report_date = Column(String(64), nullable=True)
    report_category = Column(String(128), nullable=True)
    language = Column(String(16), nullable=False, default="en")

    is_saved = Column(Boolean, nullable=False, default=False)
    is_sample = Column(Boolean, nullable=False, default=False)
    mask_patient_info = Column(Boolean, nullable=False, default=True)

    status = Column(String(64), nullable=False, default="uploaded")
    progress_stage = Column(String(64), nullable=False, default="uploaded")
    progress_percent = Column(Integer, nullable=False, default=0)
    error_message = Column(Text, nullable=True)

    processing_mode = Column(String(64), nullable=False, default="rule_based")
    raw_text_json = Column(Text, nullable=True)
    extracted_sections_json = Column(Text, nullable=True)
    summary_json = Column(Text, nullable=True)
    comprehensive_analysis_json = Column(Text, nullable=True)
    translations_json = Column(Text, nullable=True)
    urgent_notices_json = Column(Text, nullable=True)

    created_at = Column(DateTime, default=utcnow, nullable=False)
    updated_at = Column(DateTime, default=utcnow, onupdate=utcnow, nullable=False)
    user_id = Column(String(64), nullable=True, index=True)

    test_results = relationship(
        "TestResult", back_populates="report", cascade="all, delete-orphan"
    )
    term_explanations = relationship(
        "TermExplanation", back_populates="report", cascade="all, delete-orphan"
    )


class TestResult(Base):
    __tablename__ = "test_results"

    id = Column(Integer, primary_key=True, autoincrement=True)
    report_id = Column(
        String(64), ForeignKey("reports.id", ondelete="CASCADE"), nullable=False, index=True
    )
    test_name = Column(String(255), nullable=False)
    normalized_name = Column(String(255), nullable=True)
    category = Column(String(128), nullable=True)
    body_system = Column(String(128), nullable=True)

    value_raw = Column(String(128), nullable=False)
    value_numeric = Column(Float, nullable=True)
    comparator = Column(String(16), nullable=True)  # <, >, <=, >=, =
    unit = Column(String(64), nullable=True)

    ref_range_raw = Column(String(255), nullable=True)
    ref_low = Column(Float, nullable=True)
    ref_high = Column(Float, nullable=True)

    lab_flag = Column(String(64), nullable=True)
    status_label = Column(String(16), nullable=False, default="GREY")  # GREEN, AMBER, RED, GREY, BLUE
    direction = Column(String(32), nullable=True)  # within, above, below, critical, qualitative, unknown

    needs_verification = Column(Boolean, nullable=False, default=False)
    ocr_confidence = Column(Float, nullable=True)
    user_corrected = Column(Boolean, nullable=False, default=False)
    original_value_raw = Column(String(128), nullable=True)

    page_number = Column(Integer, nullable=False, default=1)
    bbox_json = Column(Text, nullable=True)
    explanation = Column(Text, nullable=True)
    source_line = Column(Text, nullable=True)

    report = relationship("Report", back_populates="test_results")


class TermExplanation(Base):
    __tablename__ = "term_explanations"

    id = Column(Integer, primary_key=True, autoincrement=True)
    report_id = Column(
        String(64), ForeignKey("reports.id", ondelete="CASCADE"), nullable=False, index=True
    )
    term = Column(String(255), nullable=False)
    full_form = Column(String(255), nullable=True)
    category = Column(String(128), nullable=True)
    body_system = Column(String(128), nullable=True)
    simple_meaning = Column(Text, nullable=False)
    purpose = Column(Text, nullable=True)
    reported_value = Column(String(128), nullable=True)
    reference_range = Column(String(255), nullable=True)
    finding_explanation = Column(Text, nullable=True)
    negation_preserved = Column(Boolean, nullable=False, default=False)
    negation_context = Column(Text, nullable=True)
    page_number = Column(Integer, nullable=False, default=1)

    report = relationship("Report", back_populates="term_explanations")


class AppSetting(Base):
    __tablename__ = "app_settings"

    key = Column(String(128), primary_key=True)
    value = Column(Text, nullable=False)
    updated_at = Column(DateTime, default=utcnow, onupdate=utcnow, nullable=False)


class User(Base):
    __tablename__ = "users"

    id = Column(String(64), primary_key=True)
    full_name = Column(String(120), nullable=False)
    username = Column(String(64), unique=True, nullable=False, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    preferred_language = Column(String(16), nullable=False, default="en")
    created_at = Column(DateTime, default=utcnow, nullable=False)


class UserSession(Base):
    __tablename__ = "user_sessions"

    token = Column(String(128), primary_key=True)
    user_id = Column(
        String(64), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )
    created_at = Column(DateTime, default=utcnow, nullable=False)


class StoredAsset(Base):
    __tablename__ = "stored_assets"

    key = Column(String(255), primary_key=True)
    report_id = Column(
        String(64), ForeignKey("reports.id", ondelete="CASCADE"), nullable=True, index=True
    )
    mime_type = Column(String(64), nullable=False, default="application/octet-stream")
    data = Column(LargeBinary, nullable=False)
    created_at = Column(DateTime, default=utcnow, nullable=False)

