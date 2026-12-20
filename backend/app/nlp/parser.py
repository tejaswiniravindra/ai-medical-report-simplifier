import re
import json
from typing import List, Dict, Any, Optional, Tuple
from backend.app.medical_dictionary.dictionary_data import MEDICAL_TERMS
from backend.app.medical_dictionary.service import find_term_entry

# Common unit normalization map for strict compatibility checking
UNIT_GROUPS = {
    "g/dl": ("mass_per_vol_g_dl", 1.0),
    "gm/dl": ("mass_per_vol_g_dl", 1.0),
    "g%": ("mass_per_vol_g_dl", 1.0),
    "mg/dl": ("mass_per_vol_mg_dl", 1.0),
    "mg%": ("mass_per_vol_mg_dl", 1.0),
    "mmol/l": ("molar_mmol_l", 1.0),
    "u/l": ("activity_u_l", 1.0),
    "iu/l": ("activity_u_l", 1.0),
    "miu/ml": ("thyroid_miu_ml", 1.0),
    "uiu/ml": ("thyroid_miu_ml", 1.0),
    "µiu/ml": ("thyroid_miu_ml", 1.0),
    "ng/ml": ("conc_ng_ml", 1.0),
    "pg/ml": ("conc_pg_ml", 1.0),
    "ng/dl": ("conc_ng_dl", 1.0),
    "ug/dl": ("conc_ug_dl", 1.0),
    "µg/dl": ("conc_ug_dl", 1.0),
    "%": ("percent", 1.0),
    "fl": ("vol_fl", 1.0),
    "pg": ("mass_pg", 1.0),
    "meq/l": ("electrolyte_meq_l", 1.0),
    "mill/cumm": ("cells_mill_cumm", 1.0),
    "million/ul": ("cells_mill_cumm", 1.0),
    "10^6/ul": ("cells_mill_cumm", 1.0),
    "/cumm": ("cells_per_cumm", 1.0),
    "cells/cumm": ("cells_per_cumm", 1.0),
    "/ul": ("cells_per_cumm", 1.0),
    "10^3/ul": ("cells_k_ul", 1.0),
    "k/ul": ("cells_k_ul", 1.0),
    "lakhs/cumm": ("cells_lakhs_cumm", 1.0),
    "mm/hr": ("esr_mm_hr", 1.0),
    "mm/1st hr": ("esr_mm_hr", 1.0),
    "ml/min/1.73m2": ("egfr", 1.0),
    "seconds": ("time_sec", 1.0),
    "sec": ("time_sec", 1.0),
}

NEGATION_PATTERNS = [
    r"\bno\s+evidence\s+of\b[^.;\n]*",
    r"\bnot\s+detected\b[^.;\n]*",
    r"\bnegative\s+for\b[^.;\n]*",
    r"\bcannot\s+exclude\b[^.;\n]*",
    r"\bno\s+significant\s+abnormality\b[^.;\n]*",
    r"\bno\s+acute\s+[^.;\n]*",
    r"\bno\s+focal\s+[^.;\n]*",
    r"\bno\s+free\s+fluid\b[^.;\n]*",
    r"\bno\s+fracture\b[^.;\n]*",
    r"\bunremarkable\b[^.;\n]*",
    r"\bwithin\s+normal\s+limits\b[^.;\n]*",
    r"\babsent\b",
    r"\bnon[\-\s]?reactive\b",
]

UNCERTAINTY_PATTERNS = [
    r"\bpossible\b",
    r"\bprobable\b",
    r"\bsuspected\b",
    r"\bmay\s+represent\b",
    r"\bcannot\s+rule\s+out\b",
    r"\bcannot\s+exclude\b",
    r"\bcorrelate\s+clinically\b",
    r"\bclinical\s+correlation\s+(?:is\s+)?advised\b",
    r"\bmild\b",
    r"\bborderline\b",
    r"\bfollow[\-\s]?up\s+advised\b",
]

URGENT_PATTERNS = [
    r"\bcritical\s+(?:value|alert|finding)\b[^.\n]*",
    r"\burgent\s+(?:review|attention|clinical\s+correlation|notification)\b[^.\n]*",
    r"\bimmediate\s+(?:medical\s+attention|clinician|physician)\b[^.\n]*",
    r"\bpanic\s+value\b[^.\n]*",
    r"\binform\s+doctor\s+immediately\b[^.\n]*",
]


def normalize_unit(unit: Optional[str]) -> Optional[str]:
    if not unit:
        return None
    u = unit.strip().lower().replace("μ", "µ").replace(" ", "")
    return u


def units_are_compatible(unit_a: Optional[str], unit_b: Optional[str]) -> bool:
    ua = normalize_unit(unit_a)
    ub = normalize_unit(unit_b)
    if not ua or not ub:
        return True
    if ua == ub:
        return True
    ga = UNIT_GROUPS.get(ua)
    gb = UNIT_GROUPS.get(ub)
    if ga and gb and ga[0] == gb[0]:
        return True
    return False


def parse_reference_range(ref_raw: Optional[str]) -> Dict[str, Any]:
    if not ref_raw:
        return {"low": None, "high": None, "type": "missing", "unit": None}
    s = ref_raw.strip()
    # Check age/sex multiple lines or ambiguous qualifiers
    if re.search(r"\b(male|female|adult|child|pediatric|trimester|m:|f:)\b", s, re.I) and (
        s.count("-") > 1 or "/" in s
    ):
        # Try extracting first clear range but mark if ambiguous unless single clear range
        pass

    # Range: e.g. 13.0 - 17.0 or 13.0–17.0 or 4,000 - 11,000
    m_range = re.search(
        r"(\d+(?:,\d{3})*(?:\.\d+)?)\s*[\-–—to]+\s*(\d+(?:,\d{3})*(?:\.\d+)?)",
        s,
        re.I,
    )
    if m_range:
        low = float(m_range.group(1).replace(",", ""))
        high = float(m_range.group(2).replace(",", ""))
        return {"low": low, "high": high, "type": "interval", "unit": None}

    # Less than: < 200 or <= 5.7
    m_lt = re.search(r"^(?:<=|<|up\s*to|below)\s*(\d+(?:,\d{3})*(?:\.\d+)?)", s, re.I)
    if m_lt:
        high = float(m_lt.group(1).replace(",", ""))
        return {"low": None, "high": high, "type": "upper_only", "unit": None}

    # Greater than: > 60 or >= 40
    m_gt = re.search(r"^(?:>=|>|above)\s*(\d+(?:,\d{3})*(?:\.\d+)?)", s, re.I)
    if m_gt:
        low = float(m_gt.group(1).replace(",", ""))
        return {"low": low, "high": None, "type": "lower_only", "unit": None}

    # Qualitative expected: Negative / Non-Reactive / Normal / Absent
    if re.search(r"\b(negative|non[\-\s]?reactive|absent|nil|normal)\b", s, re.I):
        return {"low": None, "high": None, "type": "qualitative_negative", "unit": None}

    return {"low": None, "high": None, "type": "ambiguous", "unit": None}


def classify_result(
    value_raw: str,
    value_num: Optional[float],
    comparator: Optional[str],
    unit: Optional[str],
    ref_raw: Optional[str],
    lab_flag: Optional[str],
) -> Tuple[str, str, Optional[float], Optional[float], str]:
    """
    Classify strictly against the report's printed reference range and flags.
    Returns (status_label, direction, ref_low, ref_high, note).
    Labels: GREEN, AMBER, RED, GREY, BLUE
    """
    flag_upper = (lab_flag or "").strip().upper()
    if any(k in flag_upper for k in ("CRITICAL", "PANIC", "ALERT", "HH", "LL")):
        parsed = parse_reference_range(ref_raw)
        return "RED", "critical", parsed["low"], parsed["high"], "Explicitly marked critical by the laboratory."

    parsed = parse_reference_range(ref_raw)
    ref_low, ref_high, rtype = parsed["low"], parsed["high"], parsed["type"]

    # Check qualitative results
    val_lower = (value_raw or "").strip().lower()
    if value_num is None:
        if rtype == "qualitative_negative":
            if any(w in val_lower for w in ("negative", "non-reactive", "non reactive", "absent", "nil", "normal")):
                return "GREEN", "within", None, None, "Matches the expected qualitative finding printed in the report."
            if any(w in val_lower for w in ("positive", "reactive", "present", "detected")):
                return "AMBER", "above", None, None, "Differs from the printed reference expectation."
        if any(w in val_lower for w in ("normal", "unremarkable", "clear", "intact")):
            return "BLUE", "qualitative", None, None, "Informational finding."
        if not ref_raw:
            return "BLUE", "qualitative", None, None, "Informational finding. Reference range unavailable or requires review."
        return "GREY", "unknown", None, None, "Reference range unavailable or requires review."

    # Check if reference range contains conflicting unit
    if ref_raw:
        ref_unit_match = re.search(
            r"\b(g/dl|mg/dl|mmol/l|u/l|iu/l|miu/ml|uiu/ml|ng/ml|pg/ml|%|fl|pg|meq/l|/cumm|mm/hr)\b",
            ref_raw,
            re.I,
        )
        if ref_unit_match and unit and not units_are_compatible(unit, ref_unit_match.group(1)):
            return (
                "GREY",
                "unknown",
                None,
                None,
                "Reference range unavailable or requires review (measurement unit mismatch).",
            )

    if rtype == "interval" and ref_low is not None and ref_high is not None:
        if comparator == "<" and value_num <= ref_low:
            return "GREEN", "within", ref_low, ref_high, "Reported below threshold within range."
        if value_num < ref_low:
            return "AMBER", "below", ref_low, ref_high, "Below the reference range printed in the report."
        if value_num > ref_high:
            return "AMBER", "above", ref_low, ref_high, "Above the reference range printed in the report."
        return "GREEN", "within", ref_low, ref_high, "Within the reference range printed in the report."

    if rtype == "upper_only" and ref_high is not None:
        if value_num > ref_high:
            return "AMBER", "above", None, ref_high, "Above the reference limit printed in the report."
        return "GREEN", "within", None, ref_high, "Within the reference limit printed in the report."

    if rtype == "lower_only" and ref_low is not None:
        if value_num < ref_low:
            return "AMBER", "below", ref_low, None, "Below the reference limit printed in the report."
        return "GREEN", "within", ref_low, None, "Within the reference limit printed in the report."

    # Fallback only if lab explicitly printed H/L flag with missing range
    if flag_upper in ("H", "HIGH"):
        return "AMBER", "above", None, None, "Marked High in the report; numerical reference range unavailable."
    if flag_upper in ("L", "LOW"):
        return "AMBER", "below", None, None, "Marked Low in the report; numerical reference range unavailable."

    return "GREY", "unknown", None, None, "Reference range unavailable or requires review."


def extract_report_date(text: str) -> Optional[str]:
    patterns = [
        r"(?i)(?:report\s*date|sample\s*date|date\s*of\s*report|collected\s*on|date)\s*[:\-]\s*([0-9]{1,2}[\/\-\.][0-9]{1,2}[\/\-\.][0-9]{2,4}|[0-9]{1,2}\s+[A-Za-z]{3,9}\s+[0-9]{4}|[0-9]{4}-[0-9]{2}-[0-9]{2})",
    ]
    for p in patterns:
        m = re.search(p, text)
        if m:
            return m.group(1).strip()
    return None


def detect_report_category(text: str) -> str:
    t = text.lower()
    if any(k in t for k in ("mri ", "magnetic resonance", "t1 weighted", "t2 weighted", "flair")):
        return "MRI Written Report"
    if any(k in t for k in ("ct scan", "computed tomography", "ncct", "cect", "hrct")):
        return "CT Scan Written Report"
    if any(k in t for k in ("ultrasonography", "ultrasound", "usg", "sonography")):
        return "Ultrasound Written Report"
    if any(k in t for k in ("x-ray", "radiograph", "chest pa")):
        return "X-Ray Written Report"
    if any(k in t for k in ("discharge summary", "date of admission", "date of discharge")):
        return "Discharge Summary"
    if "thyroid" in t or ("tsh" in t and ("t3" in t or "t4" in t)):
        return "Thyroid Profile"
    if "lipid" in t or ("cholesterol" in t and "triglyceride" in t):
        return "Lipid Profile"
    if "liver function" in t or ("bilirubin" in t and ("sgpt" in t or "alt" in t)):
        return "Liver Function Test"
    if "kidney function" in t or "renal function" in t or ("creatinine" in t and "urea" in t):
        return "Kidney Function Test"
    if "complete blood count" in t or ("haemoglobin" in t or "hemoglobin" in t) and "platelet" in t:
        return "Complete Blood Count"
    if any(k in t for k in ("hba1c", "fasting blood sugar", "postprandial", "fbs", "ppbs")):
        return "Blood Sugar Report"
    if "urine" in t and any(k in t for k in ("specific gravity", "pus cells", "albumin")):
        return "Urine Examination"
    return "General Laboratory Report"


def extract_narrative_sections(pages: List[Dict[str, Any]]) -> Dict[str, Any]:
    findings: List[Dict[str, Any]] = []
    impressions: List[Dict[str, Any]] = []
    recommendations: List[Dict[str, Any]] = []
    negations: List[Dict[str, Any]] = []
    uncertainties: List[Dict[str, Any]] = []
    urgent_notices: List[Dict[str, Any]] = []

    current_section = "general"
    for p in pages:
        pnum = p["page_number"]
        text = p.get("text") or ""
        for raw_line in text.splitlines():
            line = raw_line.strip()
            if not line:
                continue
            low = line.lower()

            # Section header detection
            if re.match(r"^(?:findings|observations|study\s*findings|ultrasound\s*findings|mri\s*findings)\s*[:\-]?", low):
                current_section = "findings"
                after = re.sub(r"^(?:findings|observations|study\s*findings|ultrasound\s*findings|mri\s*findings)\s*[:\-]?\s*", "", line, flags=re.I)
                if after:
                    findings.append({"text": after, "page": pnum})
                continue
            if re.match(r"^(?:impression|conclusion|summary|opinion|final\s*impression)\s*[:\-]?", low):
                current_section = "impression"
                after = re.sub(r"^(?:impression|conclusion|summary|opinion|final\s*impression)\s*[:\-]?\s*", "", line, flags=re.I)
                if after:
                    impressions.append({"text": after, "page": pnum})
                continue
            if re.match(r"^(?:advice|recommendation|recommendations|follow[\-\s]?up|instructions)\s*[:\-]?", low):
                current_section = "recommendations"
                after = re.sub(r"^(?:advice|recommendation|recommendations|follow[\-\s]?up|instructions)\s*[:\-]?\s*", "", line, flags=re.I)
                if after:
                    recommendations.append({"text": after, "page": pnum})
                continue

            if current_section == "findings" and len(line) > 12:
                findings.append({"text": line, "page": pnum})
            elif current_section == "impression" and len(line) > 8:
                impressions.append({"text": line, "page": pnum})
            elif current_section == "recommendations" and len(line) > 8:
                recommendations.append({"text": line, "page": pnum})

            # Negation preservation
            for npat in NEGATION_PATTERNS:
                for m in re.finditer(npat, line, re.I):
                    negations.append({"phrase": m.group(0).strip(), "line": line, "page": pnum})
                    break

            # Uncertainty preservation
            for upat in UNCERTAINTY_PATTERNS:
                if re.search(upat, line, re.I):
                    uncertainties.append({"line": line, "page": pnum})
                    break

            # Urgent notices already present in the report
            for urg in URGENT_PATTERNS:
                if re.search(urg, line, re.I):
                    urgent_notices.append({"text": line, "page": pnum})
                    break

    return {
        "findings": findings,
        "impressions": impressions,
        "recommendations": recommendations,
        "negations": negations,
        "uncertainties": uncertainties,
        "urgent_notices": urgent_notices,
    }


KNOWN_UNITS_RE = (
    r"(?:g/dL|gm/dL|g%|mg/dL|mg%|mmol/L|U/L|IU/L|mIU/mL|uIU/mL|µIU/mL|ng/mL|pg/mL|ng/dL|ug/dL|µg/dL|"
    r"%|fL|pg|mEq/L|mill/cumm|million/uL|10\^6/uL|cells/cumm|/cumm|/uL|10\^3/uL|K/uL|lakhs/cumm|"
    r"mm/hr|mm/1st\s*hr|mL/min/1\.73m2|seconds|sec)"
)

LAB_LINE_REGEX = re.compile(
    rf"^(?P<name>[A-Za-z][A-Za-z0-9\s\-\/\(\)\.\+%]+?)\s+"
    rf"(?:[:\-]\s*)?"
    rf"(?P<comp><=|>=|<|>)?\s*"
    rf"(?P<val>\d+(?:,\d{{3}})*(?:\.\d+)?|Negative|Positive|Non[\-\s]?Reactive|Reactive|Absent|Present|Normal|Nil)\s*"
    rf"(?P<unit>{KNOWN_UNITS_RE})?\s*"
    rf"(?P<flag>\b(?:HIGH|LOW|CRITICAL|ABNORMAL|NORMAL|H|L|HH|LL)\b)?\s*"
    rf"(?P<ref>(?:[\(\[]?\s*(?:<=|>=|<|>|up\s*to)?\s*\d+(?:,\d{{3}})*(?:\.\d+)?\s*(?:[\-–—to]+\s*\d+(?:,\d{{3}})*(?:\.\d+)?)?\s*(?:{KNOWN_UNITS_RE})?\s*[\)\]]?|"
    rf"(?:Negative|Non[\-\s]?Reactive|Absent|Nil|Normal))?)?"
    rf"(?:\s+(?P<flag2>\b(?:HIGH|LOW|CRITICAL|ABNORMAL|NORMAL|H|L|HH|LL)\b))?$",
    re.IGNORECASE,
)

SKIP_NAME_KEYWORDS = (
    "page ",
    "patient",
    "doctor",
    "dr.",
    "ref. by",
    "referred by",
    "sample",
    "collected",
    "reported",
    "age",
    "sex",
    "gender",
    "date",
    "phone",
    "address",
    "test name",
    "investigation",
    "parameter",
    "biological reference",
    "reference range",
    "method:",
    "fictional",
    "note:",
    "disclaimer",
    "impression",
    "conclusion",
    "findings",
)


def clean_ref_str(ref_raw: Optional[str]) -> Optional[str]:
    if not ref_raw:
        return None
    s = ref_raw.strip().strip("()[]").strip()
    return s if s else None


def extract_lab_results(pages: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Parse structured lab parameters across all pages, keeping exact decimal values,
    units, reference ranges, lab flags, bounding boxes, and OCR confidence.
    """
    results: List[Dict[str, Any]] = []
    seen_keys = set()

    for page in pages:
        pnum = page["page_number"]
        lines = page.get("lines") or []
        used_ocr = page.get("used_ocr", False)

        # Fallback if lines empty but text exists
        if not lines and page.get("text"):
            lines = [{"text": ln, "bbox": None, "confidence": page.get("avg_confidence", 90.0)} for ln in page["text"].splitlines()]

        for line_obj in lines:
            line_text = " ".join((line_obj.get("text") or "").split())
            if len(line_text) < 4 or len(line_text) > 160:
                continue
            low = line_text.lower()
            if any(low.startswith(sk) for sk in SKIP_NAME_KEYWORDS):
                continue

            # Try structured regex
            m = LAB_LINE_REGEX.match(line_text)
            if not m:
                # Also try colon-separated e.g. "Haemoglobin: 10.8 g/dL (Ref: 13.0 - 17.0)"
                m2 = re.match(
                    rf"^(?P<name>[A-Za-z][A-Za-z0-9\s\-\/\(\)\.]{{2,45}})\s*[:\-]\s*"
                    rf"(?P<comp><=|>=|<|>)?\s*(?P<val>\d+(?:,\d{{3}})*(?:\.\d+)?|Negative|Positive|Non[\-\s]?Reactive|Reactive)\s*"
                    rf"(?P<unit>{KNOWN_UNITS_RE})?\s*(?:\((?:Ref\.?|Range)?\s*[:\-]?\s*(?P<ref>[^\)]+)\))?\s*(?P<flag>\b(?:HIGH|LOW|CRITICAL|H|L)\b)?",
                    line_text,
                    re.I,
                )
                m = m2

            if not m:
                continue

            name = m.group("name").strip(" :-•|")
            if len(name) < 2 or len(name) > 65:
                continue
            if any(k in name.lower() for k in ("page", "date", "phone", "age", "uhid", "mrn", "report id", "sample")):
                continue

            val_token = (m.group("val") or "").strip()
            comp = (m.group("comp") or "").strip() or None
            unit = (m.group("unit") or "").strip() or None
            ref_raw = clean_ref_str(m.group("ref"))
            flag1 = m.group("flag") if "flag" in m.groupdict() else None
            flag2 = m.group("flag2") if "flag2" in m.groupdict() else None
            lab_flag = (flag1 or flag2 or "").strip() or None

            # Parse numeric carefully without changing decimal precision
            val_num: Optional[float] = None
            try:
                val_num = float(val_token.replace(",", ""))
            except ValueError:
                val_num = None

            value_raw = f"{comp} {val_token}".strip() if comp else val_token

            # Skip accidental year/date matches without unit & without ref
            if val_num is not None and 1900 <= val_num <= 2100 and not unit and not ref_raw:
                continue

            dict_entry = find_term_entry(name)
            normalized_name = dict_entry["term"] if dict_entry else name
            category = dict_entry["category"] if dict_entry else "General Laboratory"
            body_system = dict_entry["body_system"] if dict_entry else "General"

            status_label, direction, ref_low, ref_high, note = classify_result(
                value_raw=value_raw,
                value_num=val_num,
                comparator=comp,
                unit=unit,
                ref_raw=ref_raw,
                lab_flag=lab_flag,
            )

            conf = float(line_obj.get("confidence", 99.0) or 99.0)
            needs_verification = bool(used_ocr and conf < 78.0)

            dedup_key = (pnum, normalized_name.lower(), value_raw)
            if dedup_key in seen_keys:
                continue
            seen_keys.add(dedup_key)

            results.append(
                {
                    "test_name": name,
                    "normalized_name": normalized_name,
                    "category": category,
                    "body_system": body_system,
                    "value_raw": value_raw,
                    "value_numeric": val_num,
                    "comparator": comp,
                    "unit": unit,
                    "ref_range_raw": ref_raw,
                    "ref_low": ref_low,
                    "ref_high": ref_high,
                    "lab_flag": lab_flag,
                    "status_label": status_label,
                    "direction": direction,
                    "needs_verification": needs_verification,
                    "ocr_confidence": round(conf, 1),
                    "page_number": pnum,
                    "bbox": line_obj.get("bbox"),
                    "source_line": line_text,
                    "note": note,
                }
            )

    return results


def extract_medical_terms_from_text(
    pages: List[Dict[str, Any]],
    lab_results: List[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    """Identify verified medical terms across all pages, preserving negations and source pages."""
    found: Dict[str, Dict[str, Any]] = {}
    results_by_norm = {r["normalized_name"].lower(): r for r in lab_results}

    for page in pages:
        pnum = page["page_number"]
        text = page.get("text") or ""
        lines = text.splitlines()

        for entry in MEDICAL_TERMS:
            candidates = [entry["term"]] + entry.get("aliases", [])
            if entry.get("abbreviation") and len(entry["abbreviation"]) >= 2:
                candidates.append(entry["abbreviation"])

            for cand in candidates:
                if len(cand) < 2:
                    continue
                pattern = re.compile(rf"\b{re.escape(cand)}\b", re.IGNORECASE)
                for ln in lines:
                    if pattern.search(ln):
                        key = entry["term"]
                        # Check negation in the exact sentence/line
                        neg_ctx = None
                        for npat in NEGATION_PATTERNS:
                            if re.search(npat, ln, re.I):
                                neg_ctx = ln.strip()
                                break

                        matched_res = results_by_norm.get(entry["term"].lower())
                        if key not in found:
                            found[key] = {
                                "term": entry["term"],
                                "full_form": entry.get("full_form") or entry["term"],
                                "category": entry["category"],
                                "body_system": entry["body_system"],
                                "simple_meaning": entry["en"]["meaning"],
                                "purpose": entry["en"]["purpose"],
                                "reported_value": (
                                    f"{matched_res['value_raw']} {matched_res['unit'] or ''}".strip()
                                    if matched_res
                                    else None
                                ),
                                "reference_range": matched_res["ref_range_raw"] if matched_res else None,
                                "finding_explanation": matched_res["note"] if matched_res else None,
                                "negation_preserved": bool(neg_ctx),
                                "negation_context": neg_ctx,
                                "page_number": pnum,
                            }
                        break

    return list(found.values())

