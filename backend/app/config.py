import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent.parent
load_dotenv(BASE_DIR / ".env")


def _normalize_db_url(raw: str) -> str:
    url = (raw or "").strip()
    if url.startswith("postgres://"):
        url = "postgresql+psycopg2://" + url[len("postgres://") :]
    elif url.startswith("postgresql://") and "+psycopg2" not in url:
        url = "postgresql+psycopg2://" + url[len("postgresql://") :]
    return url


def _build_allowed_origins() -> list[str]:
    origins = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:4173",
        "http://127.0.0.1:4173",
    ]
    frontend_origin = os.getenv("FRONTEND_ORIGIN", "").strip().rstrip("/")
    if frontend_origin and frontend_origin not in origins:
        origins.append(frontend_origin)
    extra = os.getenv("ALLOWED_ORIGINS", "")
    for item in extra.split(","):
        cleaned = item.strip().rstrip("/")
        if cleaned and cleaned not in origins:
            origins.append(cleaned)
    return origins


_IS_VERCEL = bool(os.getenv("VERCEL"))


class Config:
    BASE_DIR = BASE_DIR
    BACKEND_DIR = BASE_DIR / "backend"
    FRONTEND_DIST_DIR = BASE_DIR / "frontend" / "dist"
    STORAGE_DIR = Path(
        os.getenv("AMRS_STORAGE_DIR", "/tmp/amrs_storage" if _IS_VERCEL else str(BACKEND_DIR / "storage"))
    )
    UPLOAD_DIR = STORAGE_DIR / "uploads"
    OUTPUT_DIR = STORAGE_DIR / "outputs"
    TEMP_DIR = STORAGE_DIR / "temp"
    TESSDATA_DIR = BACKEND_DIR / "tessdata"
    FONTS_DIR = BACKEND_DIR / "app" / "report_generator" / "fonts"
    SAMPLE_REPORTS_DIR = Path(
        os.getenv("AMRS_SAMPLES_DIR", "/tmp/amrs_samples" if _IS_VERCEL else str(BASE_DIR / "sample_reports"))
    )
    DB_PATH = Path(
        os.getenv("AMRS_DB_PATH", "/tmp/amrs.db" if _IS_VERCEL else str(BACKEND_DIR / "instance" / "amrs.db"))
    )
    DATABASE_URL = _normalize_db_url(os.getenv("DATABASE_URL", ""))
    SYNC_ANALYSIS = os.getenv("SYNC_ANALYSIS", "true" if _IS_VERCEL else "false").lower() == "true"

    FRONTEND_ORIGIN = os.getenv("FRONTEND_ORIGIN", "http://localhost:5173")
    ALLOWED_ORIGINS = _build_allowed_origins()
    ALLOW_VERCEL_PREVIEWS = os.getenv("ALLOW_VERCEL_PREVIEWS", "true").lower() == "true"

    MAX_UPLOAD_MB = int(os.getenv("MAX_UPLOAD_MB", "20"))
    MAX_CONTENT_LENGTH = MAX_UPLOAD_MB * 1024 * 1024

    OLLAMA_ENABLED = os.getenv("OLLAMA_ENABLED", "true").lower() == "true"
    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")

    AI_PROVIDER = os.getenv("AI_PROVIDER", "auto").lower()
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

    SUPPORTED_EXTENSIONS = {
        "pdf", "docx", "doc", "xlsx", "xls", "csv",
        "txt", "json", "xml", "pptx", "ppt", "png", "jpg", "jpeg", "md",
    }

    SUPPORTED_LANGUAGES = (
        "en", "kn", "hi", "ta", "te", "ml",
        "mr", "bn", "gu", "pa", "ur", "es",
    )

    TESSERACT_CMD = os.getenv("TESSERACT_CMD", "")
    TESSDATA_PREFIX = os.getenv("TESSDATA_PREFIX", "")

    @classmethod
    def ensure_dirs(cls) -> None:
        for path in (
            cls.STORAGE_DIR,
            cls.UPLOAD_DIR,
            cls.OUTPUT_DIR,
            cls.TEMP_DIR,
            cls.DB_PATH.parent,
        ):
            path.mkdir(parents=True, exist_ok=True)

