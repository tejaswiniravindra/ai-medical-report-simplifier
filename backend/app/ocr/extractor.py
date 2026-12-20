import csv
import io
import json
import os
import re
import shutil
import zipfile
from pathlib import Path
from typing import Dict, Any, List, Tuple, Optional

import cv2
import fitz  # PyMuPDF
import numpy as np
import pandas as pd
import pytesseract
from PIL import Image, ImageOps

from backend.app.config import Config

SUPPORTED_EXTENSIONS = set(Config.SUPPORTED_EXTENSIONS)

ALLOWED_MIME_PREFIXES = {
    "pdf": ("application/pdf", "application/x-pdf"),
    "jpg": ("image/jpeg", "image/pjpeg"),
    "jpeg": ("image/jpeg", "image/pjpeg"),
    "png": ("image/png",),
    "docx": ("application/vnd.openxmlformats-officedocument.wordprocessingml.document", "application/zip", "application/octet-stream"),
    "doc": ("application/msword", "application/octet-stream", "text/rtf", "application/rtf", "text/plain"),
    "xlsx": ("application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", "application/zip", "application/octet-stream"),
    "xls": ("application/vnd.ms-excel", "application/octet-stream"),
    "csv": ("text/csv", "text/plain", "application/vnd.ms-excel", "application/csv", "application/octet-stream"),
    "txt": ("text/plain", "application/octet-stream"),
    "md": ("text/markdown", "text/plain", "text/x-markdown", "application/octet-stream"),
    "json": ("application/json", "text/json", "text/plain", "application/octet-stream"),
    "xml": ("application/xml", "text/xml", "text/plain", "application/octet-stream"),
    "pptx": ("application/vnd.openxmlformats-officedocument.presentationml.presentation", "application/zip", "application/octet-stream"),
    "ppt": ("application/vnd.ms-powerpoint", "application/octet-stream"),
}


def find_tesseract_cmd() -> Optional[str]:
    if Config.TESSERACT_CMD and Path(Config.TESSERACT_CMD).exists():
        return Config.TESSERACT_CMD
    candidates = [
        shutil.which("tesseract"),
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
        str(Path.home() / "AppData" / "Local" / "Programs" / "Tesseract-OCR" / "tesseract.exe"),
    ]
    for cand in candidates:
        if cand and Path(cand).exists():
            return str(cand)
    return None


def configure_tesseract() -> Dict[str, Any]:
    cmd = find_tesseract_cmd()
    if cmd:
        pytesseract.pytesseract.tesseract_cmd = cmd
    tessdata_dir = Config.TESSDATA_DIR
    available_langs: List[str] = []
    if tessdata_dir.exists():
        os.environ["TESSDATA_PREFIX"] = str(tessdata_dir)
        for lang in ("eng", "kan", "hin"):
            if (tessdata_dir / f"{lang}.traineddata").exists():
                available_langs.append(lang)
    if cmd:
        sys_tessdata = Path(cmd).parent / "tessdata"
        if sys_tessdata.exists():
            for lang in ("eng", "kan", "hin"):
                if (sys_tessdata / f"{lang}.traineddata").exists() and lang not in available_langs:
                    available_langs.append(lang)
    return {
        "available": bool(cmd),
        "cmd": cmd,
        "tessdata_dir": str(tessdata_dir) if tessdata_dir.exists() else None,
        "languages": available_langs,
    }


def _decode_text_bytes(raw: bytes) -> str:
    for enc in ("utf-8-sig", "utf-8", "utf-16", "cp1252", "latin-1"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


def validate_uploaded_file(
    file_path: Path,
    ext: str,
    mime_type: Optional[str] = None,
) -> Tuple[bool, Optional[str], Dict[str, Any]]:
    """Validate file extension, MIME type (when provided), magic bytes, and structural readability."""
    ext = ext.lower().lstrip(".")
    if ext not in SUPPORTED_EXTENSIONS:
        return (
            False,
            f"Unsupported file format '.{ext}'. Supported: PDF, DOCX, DOC, XLSX, XLS, CSV, TXT, MD, JSON, XML, PPTX, PPT, PNG, JPG, JPEG.",
            {},
        )

    if mime_type:
        m_low = mime_type.split(";")[0].strip().lower()
        allowed = ALLOWED_MIME_PREFIXES.get(ext, ())
        if m_low and allowed and m_low not in allowed and not m_low.startswith("application/octet-stream"):
            # Allow text/* for text-based formats if browser sends generic text/plain
            if not (ext in ("csv", "txt", "md", "json", "xml") and m_low.startswith("text/")):
                return False, f"MIME type '{m_low}' does not match file extension '.{ext}'.", {}

    if not file_path.exists() or file_path.stat().st_size == 0:
        return False, "The uploaded file is empty (0 bytes).", {}

    with open(file_path, "rb") as f:
        header = f.read(32)

    if ext == "pdf":
        if not header.startswith(b"%PDF"):
            return False, "Invalid or corrupted PDF file header.", {}
        try:
            doc = fitz.open(str(file_path))
        except Exception as exc:
            return False, f"Unable to open PDF file (it may be corrupted): {exc}", {}
        try:
            if doc.is_encrypted:
                return False, "This PDF is password-protected. Please unlock it before uploading.", {}
            page_count = doc.page_count
            if page_count <= 0:
                return False, "This PDF contains zero pages.", {}
            return True, None, {"page_count": page_count}
        finally:
            doc.close()

    if ext in ("jpg", "jpeg", "png"):
        if ext in ("jpg", "jpeg") and not header.startswith(b"\xff\xd8\xff"):
            return False, "Invalid or corrupted JPEG file.", {}
        if ext == "png" and not header.startswith(b"\x89PNG\r\n\x1a\n"):
            return False, "Invalid or corrupted PNG file.", {}
        try:
            with Image.open(file_path) as im:
                im.verify()
            with Image.open(file_path) as im:
                width, height = im.size
                warnings = []
                if width < 350 or height < 350:
                    warnings.append(
                        f"Low image resolution ({width}x{height}px). OCR accuracy may be reduced."
                    )
                return True, None, {
                    "page_count": 1,
                    "width": width,
                    "height": height,
                    "warnings": warnings,
                }
        except Exception as exc:
            return False, f"Corrupted or unreadable image file: {exc}", {}

    if ext == "docx":
        try:
            import docx
            if not zipfile.is_zipfile(file_path):
                return False, "Invalid or corrupted DOCX archive.", {}
            d = docx.Document(str(file_path))
            _ = len(d.paragraphs)
            return True, None, {"page_count": 1}
        except Exception as exc:
            return False, f"Unable to read DOCX file (corrupted or unsupported): {exc}", {}

    if ext == "xlsx":
        try:
            import openpyxl
            if not zipfile.is_zipfile(file_path):
                return False, "Invalid or corrupted XLSX workbook.", {}
            wb = openpyxl.load_workbook(str(file_path), read_only=True, data_only=True)
            sheets = len(wb.sheetnames)
            wb.close()
            if sheets == 0:
                return False, "Excel workbook contains no worksheets.", {}
            return True, None, {"page_count": sheets}
        except Exception as exc:
            return False, f"Unable to read XLSX file: {exc}", {}

    if ext == "xls":
        try:
            import xlrd
            wb = xlrd.open_workbook(str(file_path))
            return True, None, {"page_count": max(1, wb.nsheets)}
        except Exception as exc:
            # Some .xls files are actually XML/HTML tables exported by tools
            txt_head = header.lstrip().lower()
            if txt_head.startswith((b"<html", b"<?xml", b"<table")):
                return True, None, {"page_count": 1}
            return False, f"Unable to read legacy XLS file: {exc}", {}

    if ext == "pptx":
        try:
            from pptx import Presentation
            if not zipfile.is_zipfile(file_path):
                return False, "Invalid or corrupted PPTX file.", {}
            prs = Presentation(str(file_path))
            return True, None, {"page_count": max(1, len(prs.slides))}
        except Exception as exc:
            return False, f"Unable to read PPTX presentation: {exc}", {}

    if ext in ("doc", "ppt"):
        # Legacy binary OLE2 or RTF/text-wrapped Office files
        is_ole = header.startswith(b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1")
        is_rtf = header.lstrip().startswith(b"{\\rtf")
        is_zip = zipfile.is_zipfile(file_path)
        if not (is_ole or is_rtf or is_zip):
            return False, f"Invalid or corrupted .{ext} file header.", {}
        return True, None, {"page_count": 1}

    if ext == "csv":
        try:
            raw = file_path.read_bytes()
            text = _decode_text_bytes(raw)
            if not text.strip():
                return False, "CSV file is empty.", {}
            return True, None, {"page_count": 1}
        except Exception as exc:
            return False, f"Unable to decode CSV file: {exc}", {}

    if ext in ("txt", "md"):
        try:
            raw = file_path.read_bytes()
            if b"\x00" in raw[:512] and not raw.startswith((b"\xff\xfe", b"\xfe\xff")):
                return False, f"File appears to be binary rather than valid .{ext} text.", {}
            text = _decode_text_bytes(raw)
            if not text.strip():
                return False, f"Uploaded .{ext} file contains no text.", {}
            return True, None, {"page_count": 1}
        except Exception as exc:
            return False, f"Unable to read .{ext} file: {exc}", {}

    if ext == "json":
        try:
            raw = file_path.read_bytes()
            text = _decode_text_bytes(raw)
            json.loads(text)
            return True, None, {"page_count": 1}
        except Exception as exc:
            return False, f"Invalid JSON syntax: {exc}", {}

    if ext == "xml":
        try:
            from lxml import etree
            parser = etree.XMLParser(resolve_entities=False, no_network=True, dtd_validation=False)
            etree.fromstring(file_path.read_bytes(), parser=parser)
            return True, None, {"page_count": 1}
        except Exception as exc:
            return False, f"Invalid or malformed XML document: {exc}", {}

    return False, f"Unsupported format '.{ext}'.", {}


def assess_image_quality(gray: np.ndarray) -> Dict[str, Any]:
    """Check blurriness via Laplacian variance and resolution."""
    h, w = gray.shape[:2]
    lap_var = float(cv2.Laplacian(gray, cv2.CV_64F).var())
    is_blurry = lap_var < 45.0
    is_low_res = w < 600 or h < 600
    warnings = []
    if is_blurry:
        warnings.append("Image appears slightly blurry; please verify extracted numbers carefully.")
    if is_low_res:
        warnings.append(f"Low resolution ({w}x{h}px) detected; please double-check decimal points.")
    return {
        "width": w,
        "height": h,
        "sharpness_score": round(lap_var, 2),
        "is_blurry": is_blurry,
        "is_low_res": is_low_res,
        "warnings": warnings,
    }


def correct_orientation_and_deskew(img_bgr: np.ndarray, tesseract_ready: bool) -> np.ndarray:
    """Detect 90/180/270 orientation via Tesseract OSD if possible, plus fine deskew."""
    rotated = img_bgr
    if tesseract_ready:
        try:
            osd = pytesseract.image_to_osd(cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB))
            for line in osd.splitlines():
                if line.startswith("Rotate:"):
                    angle = int(line.split(":")[1].strip())
                    if angle == 90:
                        rotated = cv2.rotate(img_bgr, cv2.ROTATE_90_CLOCKWISE)
                    elif angle == 180:
                        rotated = cv2.rotate(img_bgr, cv2.ROTATE_180)
                    elif angle == 270:
                        rotated = cv2.rotate(img_bgr, cv2.ROTATE_90_COUNTERCLOCKWISE)
                    break
        except Exception:
            pass

    gray = cv2.cvtColor(rotated, cv2.COLOR_BGR2GRAY)
    thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)[1]
    coords = np.column_stack(np.where(thresh > 0))
    if len(coords) > 200:
        rect = cv2.minAreaRect(coords)
        angle = rect[-1]
        if angle < -45:
            angle = -(90 + angle)
        else:
            angle = -angle
        if 0.5 < abs(angle) < 12.0:
            (h, w) = rotated.shape[:2]
            center = (w // 2, h // 2)
            M = cv2.getRotationMatrix2D(center, angle, 1.0)
            rotated = cv2.warpAffine(
                rotated, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE
            )
    return rotated


def preprocess_image_for_ocr(img_bgr: np.ndarray) -> Tuple[np.ndarray, Dict[str, Any]]:
    """Grayscale, contrast enhancement (CLAHE), denoising, gentle sharpening."""
    h, w = img_bgr.shape[:2]
    if max(h, w) < 1200:
        scale = 1400.0 / max(h, w)
        img_bgr = cv2.resize(img_bgr, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)

    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    quality = assess_image_quality(gray)

    denoised = cv2.fastNlMeansDenoising(gray, None, h=8, templateWindowSize=7, searchWindowSize=21)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    enhanced = clahe.apply(denoised)

    kernel = np.array([[0, -0.5, 0], [-0.5, 3.0, -0.5], [0, -0.5, 0]], dtype=np.float32)
    sharpened = cv2.filter2D(enhanced, -1, kernel)
    return sharpened, quality


def run_tesseract_ocr(
    gray_img: np.ndarray,
    lang_hint: str = "en",
    tess_info: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    if tess_info is None:
        tess_info = configure_tesseract()
    if not tess_info["available"]:
        return {
            "text": "",
            "lines": [],
            "avg_confidence": 0.0,
            "uncertain_tokens": [],
            "error": "Tesseract OCR binary not found.",
        }

    avail = set(tess_info["languages"])
    langs = ["eng"] if "eng" in avail else []
    if lang_hint == "kn" and "kan" in avail:
        langs.append("kan")
    elif lang_hint == "hi" and "hin" in avail:
        langs.append("hin")
    tess_lang = "+".join(langs) if langs else "eng"

    data = pytesseract.image_to_data(
        gray_img,
        lang=tess_lang,
        config="--psm 6",
        output_type=pytesseract.Output.DICT,
    )

    lines_map: Dict[Tuple[int, int, int], List[Dict[str, Any]]] = {}
    confs: List[float] = []
    uncertain_tokens: List[Dict[str, Any]] = []

    n = len(data["text"])
    for i in range(n):
        word = (data["text"][i] or "").strip()
        if not word:
            continue
        conf = float(data["conf"][i])
        if conf >= 0:
            confs.append(conf)
        key = (data["block_num"][i], data["par_num"][i], data["line_num"][i])
        token = {
            "text": word,
            "conf": conf,
            "bbox": [data["left"][i], data["top"][i], data["width"][i], data["height"][i]],
        }
        lines_map.setdefault(key, []).append(token)
        if 0 <= conf < 72 and any(ch.isalnum() for ch in word):
            uncertain_tokens.append(token)

    lines = []
    full_lines = []
    for key in sorted(lines_map.keys()):
        tokens = lines_map[key]
        line_text = " ".join(t["text"] for t in tokens)
        full_lines.append(line_text)
        x0 = min(t["bbox"][0] for t in tokens)
        y0 = min(t["bbox"][1] for t in tokens)
        x1 = max(t["bbox"][0] + t["bbox"][2] for t in tokens)
        y1 = max(t["bbox"][1] + t["bbox"][3] for t in tokens)
        avg_line_conf = sum(max(0.0, t["conf"]) for t in tokens) / max(1, len(tokens))
        lines.append(
            {
                "text": line_text,
                "bbox": [x0, y0, x1 - x0, y1 - y0],
                "confidence": round(avg_line_conf, 1),
            }
        )

    avg_conf = sum(confs) / len(confs) if confs else 0.0
    return {
        "text": "\n".join(full_lines),
        "lines": lines,
        "avg_confidence": round(avg_conf, 1),
        "uncertain_tokens": uncertain_tokens[:30],
        "tess_lang": tess_lang,
    }


def _compute_dataframe_table(df: pd.DataFrame, title: str, source_ref: str) -> Dict[str, Any]:
    """Compute exact pandas statistics, missing values, duplicates, and chart-ready series from real tabular data."""
    df_clean = df.copy()
    # Replace wholly empty rows/cols
    df_clean = df_clean.dropna(how="all")
    df_clean = df_clean.dropna(axis=1, how="all")

    columns = [str(c) if str(c).strip() else f"Column_{i+1}" for i, c in enumerate(df_clean.columns)]
    df_clean.columns = columns

    total_rows = int(len(df_clean))
    total_cols = int(len(columns))
    duplicate_rows = int(df_clean.duplicated().sum()) if total_rows > 0 else 0

    missing_by_col: Dict[str, int] = {}
    total_missing = 0
    numeric_stats: List[Dict[str, Any]] = []
    categorical_stats: List[Dict[str, Any]] = []

    for col in columns:
        series = df_clean[col]
        # Treat blank strings as missing
        blank_mask = series.isna() | (series.astype(str).str.strip() == "")
        miss_count = int(blank_mask.sum())
        if miss_count > 0:
            missing_by_col[col] = miss_count
            total_missing += miss_count

        # Attempt numeric conversion (strip commas & currency symbols safely)
        cleaned_str = series[~blank_mask].astype(str).str.replace(",", "", regex=False).str.replace(r"^[₹$€£]\s*", "", regex=True).str.strip()
        num_series = pd.to_numeric(cleaned_str, errors="coerce")
        valid_nums = num_series.dropna()

        if len(valid_nums) >= max(2, int(0.5 * max(1, total_rows - miss_count))) and len(valid_nums) > 0:
            vals = valid_nums.to_numpy(dtype=float)
            total_sum = float(np.sum(vals))
            mean_v = float(np.mean(vals))
            median_v = float(np.median(vals))
            min_v = float(np.min(vals))
            max_v = float(np.max(vals))
            std_v = float(np.std(vals, ddof=1)) if len(vals) > 1 else 0.0

            # Trend direction across rows (first half avg vs second half avg)
            trend = "stable"
            if len(vals) >= 4:
                half = len(vals) // 2
                first_avg = float(np.mean(vals[:half]))
                second_avg = float(np.mean(vals[half:]))
                if first_avg != 0:
                    pct_change = ((second_avg - first_avg) / abs(first_avg)) * 100.0
                    if pct_change > 5:
                        trend = f"increasing (+{pct_change:.1f}%)"
                    elif pct_change < -5:
                        trend = f"decreasing ({pct_change:.1f}%)"

            # Outliers via IQR
            q1, q3 = np.percentile(vals, [25, 75])
            iqr = q3 - q1
            outliers = []
            if iqr > 0:
                low_b, high_b = q1 - 1.5 * iqr, q3 + 1.5 * iqr
                outliers = [round(float(x), 4) for x in vals if x < low_b or x > high_b][:8]

            numeric_stats.append(
                {
                    "column": col,
                    "count": int(len(vals)),
                    "sum": round(total_sum, 4),
                    "mean": round(mean_v, 4),
                    "median": round(median_v, 4),
                    "min": round(min_v, 4),
                    "max": round(max_v, 4),
                    "std_dev": round(std_v, 4),
                    "trend": trend,
                    "outliers": outliers,
                }
            )
        else:
            vc = series[~blank_mask].astype(str).str.strip().value_counts().head(6)
            if len(vc) > 0:
                categorical_stats.append(
                    {
                        "column": col,
                        "unique_count": int(series[~blank_mask].astype(str).nunique()),
                        "top_values": [
                            {"value": str(k), "count": int(v), "percentage": round((int(v) / max(1, total_rows)) * 100, 1)}
                            for k, v in vc.items()
                        ],
                    }
                )

    # Preview rows (up to 150 rows for responsive UI)
    preview_df = df_clean.head(150).astype(object).fillna("")
    preview_rows = [[str(cell) for cell in row] for row in preview_df.values.tolist()]

    return {
        "title": title,
        "source_ref": source_ref,
        "columns": columns,
        "rows": preview_rows,
        "total_rows": total_rows,
        "total_cols": total_cols,
        "duplicate_rows": duplicate_rows,
        "total_missing_cells": total_missing,
        "missing_by_col": missing_by_col,
        "numeric_stats": numeric_stats,
        "categorical_stats": categorical_stats,
    }


def _lines_from_text(text: str) -> List[Dict[str, Any]]:
    return [
        {"text": ln, "bbox": None, "confidence": 99.0}
        for ln in text.splitlines()
        if ln.strip()
    ]


def _extract_docx(file_path: Path) -> Dict[str, Any]:
    import docx

    doc = docx.Document(str(file_path))
    headings: List[Dict[str, Any]] = []
    paragraphs: List[str] = []
    sections_blocks: List[Dict[str, Any]] = []
    current_heading = "Document Body"
    current_buf: List[str] = []

    for para in doc.paragraphs:
        txt = (para.text or "").strip()
        if not txt:
            continue
        style_name = (para.style.name if para.style else "") or ""
        if style_name.lower().startswith("heading") or style_name.lower() == "title":
            if current_buf:
                sections_blocks.append({"title": current_heading, "text": "\n".join(current_buf)})
                current_buf = []
            current_heading = txt
            headings.append({"level": style_name, "text": txt})
        paragraphs.append(txt)
        current_buf.append(txt)

    if current_buf:
        sections_blocks.append({"title": current_heading, "text": "\n".join(current_buf)})

    tables_out: List[Dict[str, Any]] = []
    for t_idx, tbl in enumerate(doc.tables):
        rows_data = [[(cell.text or "").strip() for cell in row.cells] for row in tbl.rows]
        if len(rows_data) >= 2:
            df = pd.DataFrame(rows_data[1:], columns=rows_data[0])
            tables_out.append(_compute_dataframe_table(df, f"Table {t_idx + 1}", f"DOCX Table {t_idx + 1}"))
        elif rows_data:
            df = pd.DataFrame(rows_data)
            tables_out.append(_compute_dataframe_table(df, f"Table {t_idx + 1}", f"DOCX Table {t_idx + 1}"))

    # Build pages from logical sections (or single page if short)
    pages_output: List[Dict[str, Any]] = []
    if not sections_blocks:
        full_text = "\n".join(paragraphs)
        pages_output.append(
            {
                "page_number": 1,
                "label": "Document",
                "width": 0,
                "height": 0,
                "image_filename": None,
                "text": full_text,
                "lines": _lines_from_text(full_text),
                "used_ocr": False,
                "avg_confidence": 99.0,
                "uncertain_tokens": [],
            }
        )
    else:
        for i, blk in enumerate(sections_blocks):
            pages_output.append(
                {
                    "page_number": i + 1,
                    "label": blk["title"],
                    "width": 0,
                    "height": 0,
                    "image_filename": None,
                    "text": blk["text"],
                    "lines": _lines_from_text(blk["text"]),
                    "used_ocr": False,
                    "avg_confidence": 99.0,
                    "uncertain_tokens": [],
                }
            )

    return {
        "pages": pages_output,
        "tables": tables_out,
        "structured_meta": {
            "format": "DOCX",
            "headings": headings,
            "paragraph_count": len(paragraphs),
            "table_count": len(tables_out),
        },
        "warnings": [],
        "extraction_status": "complete" if (paragraphs or tables_out) else "limited",
    }


def _extract_legacy_ole_text(file_path: Path, ext: str) -> Dict[str, Any]:
    raw = file_path.read_bytes()
    warnings = []
    # Check RTF
    if raw.lstrip().startswith(b"{\\rtf"):
        text = _decode_text_bytes(raw)
        text = re.sub(r"\\[a-zA-Z]+\-?\d*\s?", "", text)
        text = re.sub(r"[{}]", "", text)
        lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
        clean = "\n".join(lines)
        return {
            "pages": [
                {
                    "page_number": 1,
                    "label": "RTF/DOC Document",
                    "width": 0,
                    "height": 0,
                    "image_filename": None,
                    "text": clean,
                    "lines": _lines_from_text(clean),
                    "used_ocr": False,
                    "avg_confidence": 95.0,
                    "uncertain_tokens": [],
                }
            ],
            "tables": [],
            "structured_meta": {"format": ext.upper()},
            "warnings": [],
            "extraction_status": "complete",
        }

    # Check if disguised modern Office zip
    if zipfile.is_zipfile(file_path):
        if ext == "doc":
            return _extract_docx(file_path)
        if ext == "ppt":
            return _extract_pptx(file_path)

    # Extract UTF-16LE and ASCII printable runs from binary OLE2 .doc / .ppt
    utf16_runs = re.findall(rb"(?:[\x20-\x7e]\x00){6,}", raw)
    decoded_u16 = [r.decode("utf-16-le", errors="ignore").strip() for r in utf16_runs]
    ascii_runs = re.findall(rb"[\x20-\x7e]{8,}", raw)
    decoded_asc = [r.decode("ascii", errors="ignore").strip() for r in ascii_runs]
    # Filter out internal OLE metadata noise
    noise = ("Microsoft", "Root Entry", "WordDocument", "SummaryInformation", "Times New Roman", "Calibri", "Arial", "PowerPoint Document")
    merged = []
    seen = set()
    for s in decoded_u16 + decoded_asc:
        if any(s.startswith(n) or s == n for n in noise):
            continue
        if s not in seen and len(s) >= 6:
            seen.add(s)
            merged.append(s)

    text_out = "\n".join(merged)
    warnings.append(
        f"Legacy binary .{ext} format detected: extracted readable text streams, though complex formatting/tables may be incomplete. Converting to .{ext}x provides fuller fidelity."
    )
    return {
        "pages": [
            {
                "page_number": 1,
                "label": f"Legacy {ext.upper()} Stream",
                "width": 0,
                "height": 0,
                "image_filename": None,
                "text": text_out,
                "lines": _lines_from_text(text_out),
                "used_ocr": False,
                "avg_confidence": 75.0,
                "uncertain_tokens": [],
            }
        ],
        "tables": [],
        "structured_meta": {"format": ext.upper(), "legacy_binary": True},
        "warnings": warnings,
        "extraction_status": "partial" if text_out.strip() else "limited",
    }


def _extract_excel(file_path: Path, ext: str) -> Dict[str, Any]:
    pages_output: List[Dict[str, Any]] = []
    tables_out: List[Dict[str, Any]] = []
    warnings: List[str] = []
    sheet_summaries: List[Dict[str, Any]] = []

    engine = "openpyxl" if ext == "xlsx" else "xlrd"
    try:
        xl = pd.ExcelFile(str(file_path), engine=engine)
        sheet_names = xl.sheet_names
    except Exception:
        # Fallback HTML/XML disguised .xls
        dfs = pd.read_html(str(file_path))
        for idx, df in enumerate(dfs):
            tbl = _compute_dataframe_table(df, f"Table {idx + 1}", f"Sheet {idx + 1}")
            tables_out.append(tbl)
            txt = df.head(80).to_string(index=False)
            pages_output.append(
                {
                    "page_number": idx + 1,
                    "label": f"Table {idx + 1}",
                    "width": 0,
                    "height": 0,
                    "image_filename": None,
                    "text": txt,
                    "lines": _lines_from_text(txt),
                    "used_ocr": False,
                    "avg_confidence": 99.0,
                    "uncertain_tokens": [],
                }
            )
        return {
            "pages": pages_output,
            "tables": tables_out,
            "structured_meta": {"format": ext.upper(), "sheets": [t["title"] for t in tables_out]},
            "warnings": warnings,
            "extraction_status": "complete" if tables_out else "limited",
        }

    for idx, sheet in enumerate(sheet_names):
        df = xl.parse(sheet)
        if df.empty:
            warnings.append(f"Worksheet '{sheet}' is empty.")
            continue
        tbl = _compute_dataframe_table(df, f"Sheet: {sheet}", f"Sheet '{sheet}'")
        tables_out.append(tbl)
        sheet_summaries.append(
            {
                "sheet": sheet,
                "rows": tbl["total_rows"],
                "columns": tbl["total_cols"],
                "column_names": tbl["columns"],
            }
        )

        # Readable text representation preserving sheet ref
        csv_preview = df.head(120).fillna("").to_csv(index=False)
        pages_output.append(
            {
                "page_number": len(pages_output) + 1,
                "label": f"Sheet: {sheet}",
                "width": 0,
                "height": 0,
                "image_filename": None,
                "text": f"=== Worksheet: {sheet} ({tbl['total_rows']} rows x {tbl['total_cols']} cols) ===\n{csv_preview}",
                "lines": _lines_from_text(csv_preview),
                "used_ocr": False,
                "avg_confidence": 99.0,
                "uncertain_tokens": [],
            }
        )

    if not pages_output:
        pages_output.append(
            {
                "page_number": 1,
                "label": "Empty Workbook",
                "width": 0,
                "height": 0,
                "image_filename": None,
                "text": "",
                "lines": [],
                "used_ocr": False,
                "avg_confidence": 99.0,
                "uncertain_tokens": [],
            }
        )

    return {
        "pages": pages_output,
        "tables": tables_out,
        "structured_meta": {
            "format": ext.upper(),
            "sheet_count": len(sheet_names),
            "sheets": sheet_summaries,
        },
        "warnings": warnings,
        "extraction_status": "complete" if tables_out else "limited",
    }


def _extract_csv(file_path: Path) -> Dict[str, Any]:
    raw_text = _decode_text_bytes(file_path.read_bytes())
    # Auto-detect delimiter
    try:
        dialect = csv.Sniffer().sniff(raw_text[:4096], delimiters=",;\t|")
        sep = dialect.delimiter
    except Exception:
        sep = ","

    df = pd.read_csv(io.StringIO(raw_text), sep=sep)
    tbl = _compute_dataframe_table(df, "CSV Dataset", "CSV Table")
    preview_text = df.head(150).fillna("").to_csv(index=False)

    return {
        "pages": [
            {
                "page_number": 1,
                "label": f"CSV Data ({tbl['total_rows']} rows x {tbl['total_cols']} cols)",
                "width": 0,
                "height": 0,
                "image_filename": None,
                "text": preview_text,
                "lines": _lines_from_text(preview_text),
                "used_ocr": False,
                "avg_confidence": 99.0,
                "uncertain_tokens": [],
            }
        ],
        "tables": [tbl],
        "structured_meta": {
            "format": "CSV",
            "delimiter": sep,
            "rows": tbl["total_rows"],
            "columns": tbl["columns"],
        },
        "warnings": [],
        "extraction_status": "complete",
    }


def _extract_text_or_md(file_path: Path, ext: str) -> Dict[str, Any]:
    text = _decode_text_bytes(file_path.read_bytes())
    headings: List[Dict[str, Any]] = []
    if ext == "md":
        for ln in text.splitlines():
            m = re.match(r"^(#{1,6})\s+(.+)$", ln.strip())
            if m:
                headings.append({"level": f"H{len(m.group(1))}", "text": m.group(2).strip()})

    # Split large text into ~3500-char logical sections for clean paging
    chunks = [text[i : i + 3500] for i in range(0, len(text), 3500)] or [""]
    pages_output = []
    for idx, ch in enumerate(chunks):
        pages_output.append(
            {
                "page_number": idx + 1,
                "label": f"Section {idx + 1}" if len(chunks) > 1 else f"{ext.upper()} Document",
                "width": 0,
                "height": 0,
                "image_filename": None,
                "text": ch,
                "lines": _lines_from_text(ch),
                "used_ocr": False,
                "avg_confidence": 99.0,
                "uncertain_tokens": [],
            }
        )
    return {
        "pages": pages_output,
        "tables": [],
        "structured_meta": {
            "format": ext.upper(),
            "headings": headings,
            "char_count": len(text),
            "line_count": len(text.splitlines()),
        },
        "warnings": [],
        "extraction_status": "complete",
    }


def _inspect_json_schema(obj: Any, depth: int = 0) -> Dict[str, Any]:
    if isinstance(obj, dict):
        return {
            "type": "object",
            "key_count": len(obj),
            "keys": list(obj.keys())[:40],
            "max_depth": max([depth] + [_inspect_json_schema(v, depth + 1)["max_depth"] for v in list(obj.values())[:20]]),
        }
    if isinstance(obj, list):
        item_types = sorted({type(x).__name__ for x in obj[:100]})
        return {
            "type": "array",
            "length": len(obj),
            "item_types": item_types,
            "max_depth": max([depth] + [_inspect_json_schema(x, depth + 1)["max_depth"] for x in obj[:15]]),
        }
    return {"type": type(obj).__name__, "max_depth": depth}


def _extract_json(file_path: Path) -> Dict[str, Any]:
    raw_text = _decode_text_bytes(file_path.read_bytes())
    data = json.loads(raw_text)
    pretty = json.dumps(data, indent=2, ensure_ascii=False)
    schema = _inspect_json_schema(data)

    tables_out: List[Dict[str, Any]] = []
    inconsistencies: List[str] = []

    # If top-level is list of dicts, or dict containing a main list of dicts, convert to tabular stats!
    records = None
    table_title = "JSON Records"
    if isinstance(data, list) and data and all(isinstance(x, dict) for x in data[:20]):
        records = data
    elif isinstance(data, dict):
        for k, v in data.items():
            if isinstance(v, list) and len(v) >= 2 and all(isinstance(x, dict) for x in v[:20]):
                records = v
                table_title = f"JSON Array: {k}"
                break

    if records is not None:
        key_sets = [set(r.keys()) for r in records[:200] if isinstance(r, dict)]
        if key_sets:
            all_keys = set().union(*key_sets)
            common_keys = set.intersection(*key_sets)
            optional_keys = sorted(all_keys - common_keys)
            if optional_keys:
                inconsistencies.append(
                    f"Inconsistent keys across array objects — missing in some items: {', '.join(optional_keys[:10])}"
                )
        df = pd.json_normalize(records[:500])
        tables_out.append(_compute_dataframe_table(df, table_title, "JSON Records"))
    elif isinstance(data, dict):
        # Key-Value summary table for flat or nested dicts
        kv_rows = [{"Key": str(k), "Type": type(v).__name__, "Value Preview": str(v)[:120]} for k, v in list(data.items())[:100]]
        if kv_rows:
            tables_out.append(_compute_dataframe_table(pd.DataFrame(kv_rows), "JSON Top-Level Keys", "JSON Root"))

    chunks = [pretty[i : i + 3500] for i in range(0, len(pretty), 3500)] or [""]
    pages_output = [
        {
            "page_number": i + 1,
            "label": f"JSON Chunk {i + 1}" if len(chunks) > 1 else "JSON Document",
            "width": 0,
            "height": 0,
            "image_filename": None,
            "text": ch,
            "lines": _lines_from_text(ch),
            "used_ocr": False,
            "avg_confidence": 99.0,
            "uncertain_tokens": [],
        }
        for i, ch in enumerate(chunks)
    ]

    return {
        "pages": pages_output,
        "tables": tables_out,
        "structured_meta": {
            "format": "JSON",
            "schema": schema,
            "inconsistencies": inconsistencies,
        },
        "warnings": inconsistencies,
        "extraction_status": "complete",
    }


def _extract_xml(file_path: Path) -> Dict[str, Any]:
    from lxml import etree

    parser = etree.XMLParser(resolve_entities=False, no_network=True, dtd_validation=False)
    raw_bytes = file_path.read_bytes()
    root = etree.fromstring(raw_bytes, parser=parser)

    tag_counts: Dict[str, int] = {}
    attr_keys: set = set()
    lines_out: List[str] = []
    element_rows: List[Dict[str, str]] = []

    for elem in root.iter():
        if not isinstance(elem.tag, str):
            continue
        tag = elem.tag.split("}")[-1]
        tag_counts[tag] = tag_counts.get(tag, 0) + 1
        for ak in elem.attrib.keys():
            attr_keys.add(ak)
        txt = (elem.text or "").strip()
        attrs_str = " ".join(f'{k}="{v}"' for k, v in elem.attrib.items())
        if txt or attrs_str:
            lines_out.append(f"<{tag}{(' ' + attrs_str) if attrs_str else ''}> {txt}")
            if len(element_rows) < 200:
                element_rows.append({"Element": tag, "Attributes": attrs_str or "-", "Value": txt[:140] or "-"})

    # Also detect repeating child records (e.g. <items><item>...</item></items>)
    tables_out: List[Dict[str, Any]] = []
    children = [c for c in root if isinstance(c.tag, str)]
    if len(children) >= 2:
        child_tags = {c.tag.split("}")[-1] for c in children}
        if len(child_tags) == 1:
            rec_rows = []
            for c in children[:300]:
                row_dict = {f"@{k}": v for k, v in c.attrib.items()}
                for sub in c:
                    if isinstance(sub.tag, str):
                        row_dict[sub.tag.split("}")[-1]] = (sub.text or "").strip()
                if row_dict:
                    rec_rows.append(row_dict)
            if rec_rows:
                tables_out.append(_compute_dataframe_table(pd.DataFrame(rec_rows), f"XML Records (<{list(child_tags)[0]}>)", "XML Tree"))

    if not tables_out and element_rows:
        tables_out.append(_compute_dataframe_table(pd.DataFrame(element_rows), "XML Elements & Attributes", "XML Tree"))

    full_text = _decode_text_bytes(raw_bytes)
    chunks = [full_text[i : i + 3500] for i in range(0, len(full_text), 3500)] or [""]
    pages_output = [
        {
            "page_number": i + 1,
            "label": f"XML Part {i + 1}" if len(chunks) > 1 else f"XML (<{root.tag.split('}')[-1]}>)",
            "width": 0,
            "height": 0,
            "image_filename": None,
            "text": ch,
            "lines": _lines_from_text(ch),
            "used_ocr": False,
            "avg_confidence": 99.0,
            "uncertain_tokens": [],
        }
        for i, ch in enumerate(chunks)
    ]

    return {
        "pages": pages_output,
        "tables": tables_out,
        "structured_meta": {
            "format": "XML",
            "root_tag": root.tag.split("}")[-1],
            "unique_tags": len(tag_counts),
            "tag_frequencies": dict(sorted(tag_counts.items(), key=lambda x: -x[1])[:25]),
            "attributes": sorted(attr_keys)[:25],
        },
        "warnings": [],
        "extraction_status": "complete",
    }


def _extract_pptx(file_path: Path) -> Dict[str, Any]:
    from pptx import Presentation

    prs = Presentation(str(file_path))
    pages_output: List[Dict[str, Any]] = []
    tables_out: List[Dict[str, Any]] = []
    slide_titles: List[str] = []
    warnings: List[str] = []

    for idx, slide in enumerate(prs.slides):
        s_num = idx + 1
        title_text = slide.shapes.title.text.strip() if slide.shapes.title and slide.shapes.title.text else f"Slide {s_num}"
        slide_titles.append(title_text)
        parts: List[str] = [f"[Slide {s_num}: {title_text}]"]

        for shape in slide.shapes:
            if shape.has_text_frame:
                for p in shape.text_frame.paragraphs:
                    t = (p.text or "").strip()
                    if t and t != title_text:
                        parts.append(t)
            if shape.has_table:
                rows_data = [[(cell.text or "").strip() for cell in row.cells] for row in shape.table.rows]
                if len(rows_data) >= 2:
                    df = pd.DataFrame(rows_data[1:], columns=rows_data[0])
                    tables_out.append(_compute_dataframe_table(df, f"Slide {s_num} Table", f"Slide {s_num}"))
                    parts.append(df.to_string(index=False))

        if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
            notes = (slide.notes_slide.notes_text_frame.text or "").strip()
            if notes:
                parts.append(f"Speaker Notes: {notes}")

        slide_text = "\n".join(parts)
        if len(parts) <= 1:
            warnings.append(f"Slide {s_num} contains minimal or no extractable text (may be image-only).")

        pages_output.append(
            {
                "page_number": s_num,
                "label": f"Slide {s_num}: {title_text[:40]}",
                "width": 0,
                "height": 0,
                "image_filename": None,
                "text": slide_text,
                "lines": _lines_from_text(slide_text),
                "used_ocr": False,
                "avg_confidence": 99.0,
                "uncertain_tokens": [],
            }
        )

    return {
        "pages": pages_output,
        "tables": tables_out,
        "structured_meta": {
            "format": "PPTX",
            "slide_count": len(prs.slides),
            "slide_titles": slide_titles,
        },
        "warnings": warnings,
        "extraction_status": "complete" if pages_output else "limited",
    }


def extract_document_pages(
    file_path: Path,
    file_type: str,
    pages_dir: Path,
    lang_hint: str = "en",
    progress_cb=None,
    cancel_check=None,
) -> Dict[str, Any]:
    """
    Unified extractor across PDF (digital/scanned), DOCX/DOC, XLSX/XLS, CSV, TXT, MD,
    JSON, XML, PPTX/PPT, and Images (PNG/JPG/JPEG).
    """
    pages_dir.mkdir(parents=True, exist_ok=True)
    tess_info = configure_tesseract()
    ext = file_type.lower().lstrip(".")

    if ext == "pdf":
        pages_output: List[Dict[str, Any]] = []
        warnings: List[str] = []
        tables_out: List[Dict[str, Any]] = []
        doc = fitz.open(str(file_path))
        total_pages = doc.page_count
        incomplete_ocr = False
        try:
            for idx in range(total_pages):
                if cancel_check and cancel_check():
                    raise InterruptedError("Processing cancelled by user.")
                page_num = idx + 1
                page = doc.load_page(idx)

                pix = page.get_pixmap(dpi=200)
                page_img_path = pages_dir / f"page_{page_num}.png"
                pix.save(str(page_img_path))

                text_dict = page.get_text("dict")
                digital_lines: List[Dict[str, Any]] = []
                raw_text = page.get_text("text") or ""

                # Extract native PDF tables where PyMuPDF detects them
                try:
                    tabs = page.find_tables()
                    for t_i, tab in enumerate(tabs.tables):
                        rows = tab.extract()
                        if rows and len(rows) >= 2:
                            cols = [str(c or f"Col_{j+1}").strip() for j, c in enumerate(rows[0])]
                            df = pd.DataFrame(rows[1:], columns=cols)
                            tables_out.append(_compute_dataframe_table(df, f"Page {page_num} Table {t_i+1}", f"Page {page_num}"))
                except Exception:
                    pass

                scale = 200.0 / 72.0
                words = page.get_text("words") or []
                if words:
                    # Group words on the same horizontal row so columnar PDF tables stay intact on one line
                    sorted_words = sorted(words, key=lambda w: (round(((w[1] + w[3]) * 0.5) / 5.0), w[0]))
                    row_groups: List[List[Any]] = []
                    current_y: Optional[float] = None
                    for w in sorted_words:
                        ymid = (w[1] + w[3]) * 0.5
                        if current_y is None or abs(ymid - current_y) > 4.5:
                            row_groups.append([w])
                            current_y = ymid
                        else:
                            row_groups[-1].append(w)

                    for grp in row_groups:
                        grp.sort(key=lambda w: w[0])
                        row_txt = " ".join(str(w[4]).strip() for w in grp if str(w[4]).strip())
                        row_txt = " ".join(row_txt.split())
                        if not row_txt:
                            continue
                        x0 = min(w[0] for w in grp)
                        y0 = min(w[1] for w in grp)
                        x1 = max(w[2] for w in grp)
                        y1 = max(w[3] for w in grp)
                        digital_lines.append(
                            {
                                "text": row_txt,
                                "bbox": [
                                    int(x0 * scale),
                                    int(y0 * scale),
                                    int((x1 - x0) * scale),
                                    int((y1 - y0) * scale),
                                ],
                                "confidence": 99.0,
                            }
                        )
                else:
                    for block in text_dict.get("blocks", []):
                        if block.get("type") != 0:
                            continue
                        for line in block.get("lines", []):
                            spans_text = "".join(s.get("text", "") for s in line.get("spans", []))
                            spans_text = " ".join(spans_text.split())
                            if not spans_text:
                                continue
                            bx = line.get("bbox", [0, 0, 0, 0])
                            digital_lines.append(
                                {
                                    "text": spans_text,
                                    "bbox": [
                                        int(bx[0] * scale),
                                        int(bx[1] * scale),
                                        int((bx[2] - bx[0]) * scale),
                                        int((bx[3] - bx[1]) * scale),
                                    ],
                                    "confidence": 99.0,
                                }
                            )

                stripped_len = len(raw_text.strip())
                used_ocr = False
                ocr_conf = 99.0
                uncertain_tokens: List[Dict[str, Any]] = []
                page_lines = digital_lines

                if stripped_len < 40:
                    used_ocr = True
                    img_bgr = cv2.imread(str(page_img_path))
                    if img_bgr is not None:
                        oriented = correct_orientation_and_deskew(img_bgr, tess_info["available"])
                        preprocessed, quality = preprocess_image_for_ocr(oriented)
                        warnings.extend(quality.get("warnings", []))
                        ocr_res = run_tesseract_ocr(preprocessed, lang_hint=lang_hint, tess_info=tess_info)
                        if not ocr_res["text"].strip() and "kan" in tess_info["languages"] and lang_hint == "en":
                            ocr_res = run_tesseract_ocr(preprocessed, lang_hint="kn", tess_info=tess_info)
                        raw_text = ocr_res["text"]
                        page_lines = ocr_res["lines"]
                        ocr_conf = ocr_res["avg_confidence"]
                        uncertain_tokens = ocr_res["uncertain_tokens"]
                        if ocr_conf < 60 or not raw_text.strip():
                            incomplete_ocr = True
                            warnings.append(f"Page {page_num}: Scanned OCR extraction was partial or low-confidence ({ocr_conf}%).")

                pages_output.append(
                    {
                        "page_number": page_num,
                        "label": f"Page {page_num}",
                        "width": pix.width,
                        "height": pix.height,
                        "image_filename": f"page_{page_num}.png",
                        "text": raw_text,
                        "lines": page_lines,
                        "used_ocr": used_ocr,
                        "avg_confidence": ocr_conf,
                        "uncertain_tokens": uncertain_tokens,
                    }
                )
                if progress_cb:
                    progress_cb(page_num, total_pages)
        finally:
            doc.close()

        return {
            "pages": pages_output,
            "page_count": len(pages_output),
            "tables": tables_out,
            "structured_meta": {"format": "PDF", "page_count": len(pages_output), "table_count": len(tables_out)},
            "warnings": list(dict.fromkeys(warnings)),
            "extraction_status": "partial" if incomplete_ocr else "complete",
            "tesseract": tess_info,
        }

    if ext in ("jpg", "jpeg", "png"):
        if cancel_check and cancel_check():
            raise InterruptedError("Processing cancelled by user.")
        with Image.open(file_path) as pil_im:
            pil_im = ImageOps.exif_transpose(pil_im).convert("RGB")
            img_bgr = cv2.cvtColor(np.array(pil_im), cv2.COLOR_RGB2BGR)

        oriented = correct_orientation_and_deskew(img_bgr, tess_info["available"])
        page_img_path = pages_dir / "page_1.png"
        cv2.imwrite(str(page_img_path), oriented)

        preprocessed, quality = preprocess_image_for_ocr(oriented)
        warnings = list(quality.get("warnings", []))
        ocr_res = run_tesseract_ocr(preprocessed, lang_hint=lang_hint, tess_info=tess_info)
        h, w = oriented.shape[:2]

        ext_status = "complete"
        if not ocr_res["text"].strip():
            ext_status = "limited"
            warnings.append("No readable text was detected in this image via OCR (it may be a photo/diagram without text).")
        elif ocr_res["avg_confidence"] < 65:
            ext_status = "partial"
            warnings.append(f"OCR confidence is {ocr_res['avg_confidence']}%; some text in the image may be incomplete.")

        if progress_cb:
            progress_cb(1, 1)

        return {
            "pages": [
                {
                    "page_number": 1,
                    "label": "Image (OCR)",
                    "width": w,
                    "height": h,
                    "image_filename": "page_1.png",
                    "text": ocr_res["text"],
                    "lines": ocr_res["lines"],
                    "used_ocr": True,
                    "avg_confidence": ocr_res["avg_confidence"],
                    "uncertain_tokens": ocr_res["uncertain_tokens"],
                }
            ],
            "page_count": 1,
            "tables": [],
            "structured_meta": {
                "format": ext.upper(),
                "width": w,
                "height": h,
                "sharpness_score": quality.get("sharpness_score"),
                "ocr_confidence": ocr_res["avg_confidence"],
            },
            "warnings": list(dict.fromkeys(warnings)),
            "extraction_status": ext_status,
            "tesseract": tess_info,
        }

    # Structured & Document formats
    if progress_cb:
        progress_cb(1, 2)

    if ext == "docx":
        res = _extract_docx(file_path)
    elif ext in ("doc", "ppt"):
        res = _extract_legacy_ole_text(file_path, ext)
    elif ext in ("xlsx", "xls"):
        res = _extract_excel(file_path, ext)
    elif ext == "csv":
        res = _extract_csv(file_path)
    elif ext in ("txt", "md"):
        res = _extract_text_or_md(file_path, ext)
    elif ext == "json":
        res = _extract_json(file_path)
    elif ext == "xml":
        res = _extract_xml(file_path)
    elif ext == "pptx":
        res = _extract_pptx(file_path)
    else:
        raise ValueError(f"Unsupported file format '.{ext}'.")

    if progress_cb:
        progress_cb(2, 2)

    res["page_count"] = len(res["pages"])
    res["tesseract"] = tess_info
    return res
