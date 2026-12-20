import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_ZIP = ROOT / "AMRS_Project.zip"

EXCLUDE_DIRS = {
    ".venv",
    "venv",
    "node_modules",
    "dist",
    ".git",
    "__pycache__",
    ".pytest_cache",
    "storage",
    "instance",
}

EXCLUDE_FILES = {".env", "AMRS_Project.zip", "amrs.db"}


def package_zip():
    if OUT_ZIP.exists():
        OUT_ZIP.unlink()
    count = 0
    with zipfile.ZipFile(OUT_ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in ROOT.rglob("*"):
            if path.is_dir():
                continue
            rel = path.relative_to(ROOT)
            if any(part in EXCLUDE_DIRS for part in rel.parts):
                continue
            if rel.name in EXCLUDE_FILES or rel.suffix in (".pyc", ".pyo", ".log", ".db"):
                continue
            zf.write(path, arcname=str(Path("AMRS") / rel))
            count += 1
    print(f"Created {OUT_ZIP} with {count} files ({OUT_ZIP.stat().st_size / (1024 * 1024):.2f} MB)")


if __name__ == "__main__":
    package_zip()

