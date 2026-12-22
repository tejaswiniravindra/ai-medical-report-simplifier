import json
import re
from typing import Any, Dict, List, Optional
import requests

from backend.app.config import Config
from backend.app.medical_dictionary.service import find_term_entry
from backend.app.utils.privacy import neutralize_prompt_injection, EDUCATIONAL_DISCLAIMER


MEDICAL_ONLY_SYSTEM_PROMPT = (
    "You are an educational medical report analyzer. Perform ONLY medical analysis.\n"
    "STRICT EXCLUSIONS — NEVER include, repeat, or reference ANY of the following in your output:\n"
    "- Patient name, age, gender, sex, or ID / MRN / UHID\n"
    "- Doctor name, clinician name, lab technician, or hospital / clinic / lab name\n"
    "- Date of birth, report date, collection date, or screenshot date\n"
    "- Filename, file size, format, or image metadata\n"
    "- Full raw text or verbatim OCR dump extracted from the document\n"
    "- General document summary\n\n"
    "STRICT ANALYSIS RULES:\n"
    "1. Analyze ONLY actual medical findings present in the input (blood tests, reference ranges, lab flags, vital signs, clinical/radiology observations).\n"
    "2. Identify normal and abnormal findings clearly.\n"
    "3. For abnormal values, explain what the measurement is and why being high or low may matter in simple, plain language.\n"
    "4. Analyze vital signs (blood pressure, pulse/heart rate, temperature, SpO2, respiratory rate, BMI) if present.\n"
    "5. Explain possible health concerns in simple language without making a definitive diagnosis.\n"
    "6. Highlight any findings that may require prompt medical attention.\n"
    "7. Provide practical next steps, lifestyle/monitoring recommendations, and clear doctor consultation advice.\n"
    "8. NEVER invent test results, reference ranges, vital signs, or diagnoses.\n"
    "9. If medical information is insufficient or unreadable, state that clearly.\n"
    "10. Return ONLY valid JSON with exact keys:\n"
    '  "overall_health_assessment": string,\n'
    '  "normal_findings": array of strings,\n'
    '  "abnormal_findings": array of strings,\n'
    '  "medical_concerns": array of strings,\n'
    '  "recommendations": array of strings,\n'
    '  "doctor_consultation_advice": string'
)


def strip_non_medical_details(text: str) -> str:
    """
    Strip patient demographics, IDs, doctor/hospital names, dates, and filenames
    before sending medical content to an AI prompt.
    """
    if not text:
        return ""
    cleaned = text
    patterns = [
        # Patient / personal identifiers
        r"(?im)^(?:patient\s*name|name\s*of\s*patient|patient|mr\.?|mrs\.?|ms\.?)\s*[:\-].*$",
        r"(?im)^(?:age|gender|sex|age\s*[/&]\s*sex|age\s*[/&]\s*gender|dob|date\s*of\s*birth)\s*[:\-].*$",
        r"(?im)^(?:patient\s*id|mrn|uhid|reg(?:istration)?\.?\s*no\.?|lab\s*no\.?|accession\s*no\.?|sample\s*id|barcode|bill\s*no\.?)\s*[:\-].*$",
        # Doctor / hospital / facility identifiers
        r"(?im)^(?:referred\s*by|ref\.?\s*by|dr\.?|doctor|physician|consultant|reported\s*by|pathologist|radiologist|signed\s*by|technician)\s*[:\-].*$",
        r"(?im)^(?:hospital|clinic|diagnostic\s*center|laboratory|lab\s*name|medical\s*center|address|branch|location)\s*[:\-].*$",
        # Dates and timestamps
        r"(?im)^(?:report\s*date|sample\s*date|collection\s*date|collected\s*on|reported\s*on|received\s*on|printed\s*on|date\s*of\s*report|date|time|timestamp)\s*[:\-].*$",
        # Contact info
        r"(?im)^(?:phone|mobile|tel|contact|email|website|url)\s*[:\-].*$",
        r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b",
        r"https?://\S+",
    ]
    for pat in patterns:
        cleaned = re.sub(pat, "", cleaned)

    # Inline age/sex/doctor mentions
    cleaned = re.sub(r"\b\d{1,3}\s*(?:yrs?|years?)\s*[/,]\s*(?:male|female|m|f)\b", "", cleaned, flags=re.I)
    cleaned = re.sub(r"\bDr\.\s+[A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z]+){0,2}\b", "", cleaned)
    # Remove blank excess lines
    lines = [ln.strip() for ln in cleaned.splitlines() if ln.strip()]
    return "\n".join(lines)


def extract_vital_signs(text: str) -> List[Dict[str, Any]]:
    """
    Extract real vital signs (BP, Pulse/HR, Temperature, SpO2, Respiratory Rate, BMI)
    only when explicitly printed in the uploaded report. Never invents values.
    """
    if not text:
        return []

    vitals: List[Dict[str, Any]] = []
    seen = set()

    # Blood Pressure (e.g. BP: 120/80 mmHg)
    bp_match = re.search(
        r"\b(?:blood\s*pressure|b\.?p\.?)\s*[:\-=]?\s*(\d{2,3})\s*/\s*(\d{2,3})\s*(?:mm\s*hg)?",
        text,
        re.I,
    )
    if bp_match:
        sys_v, dia_v = int(bp_match.group(1)), int(bp_match.group(2))
        if 60 <= sys_v <= 260 and 30 <= dia_v <= 160:
            if sys_v >= 140 or dia_v >= 90:
                status, label = "ABNORMAL", "elevated"
                note = "Blood pressure is elevated compared to typical adult levels (usually under 120/80 mmHg)."
            elif sys_v >= 130 or dia_v >= 80:
                status, label = "ABNORMAL", "borderline high"
                note = "Blood pressure is slightly above the typical optimal range (under 120/80 mmHg)."
            elif sys_v < 90 or dia_v < 60:
                status, label = "ABNORMAL", "low"
                note = "Blood pressure is lower than typical adult levels (around 90/60 to 120/80 mmHg)."
            else:
                status, label = "NORMAL", "normal"
                note = "Blood pressure is within the typical healthy adult range."
            vitals.append({
                "name": "Blood Pressure",
                "value": f"{sys_v}/{dia_v}",
                "unit": "mmHg",
                "status": status,
                "direction": label,
                "explanation": note,
            })
            seen.add("bp")

    # Pulse / Heart Rate
    hr_match = re.search(
        r"\b(?:pulse(?:\s*rate)?|heart\s*rate|h\.?r\.?)\s*[:\-=]?\s*(\d{2,3})\s*(?:bpm|beats?\s*/?\s*min|/min)?",
        text,
        re.I,
    )
    if hr_match and "hr" not in seen:
        hr_v = int(hr_match.group(1))
        if 30 <= hr_v <= 230:
            if hr_v > 100:
                status, label = "ABNORMAL", "above"
                note = "Heart rate is faster than the typical resting adult range (60–100 bpm)."
            elif hr_v < 60:
                status, label = "ABNORMAL", "below"
                note = "Heart rate is slower than the typical resting adult range (60–100 bpm)."
            else:
                status, label = "NORMAL", "normal"
                note = "Heart rate is within the typical resting adult range (60–100 bpm)."
            vitals.append({
                "name": "Pulse / Heart Rate",
                "value": str(hr_v),
                "unit": "bpm",
                "status": status,
                "direction": label,
                "explanation": note,
            })
            seen.add("hr")

    # Temperature (°F or °C)
    temp_match = re.search(
        r"\b(?:temp(?:erature)?)\s*[:\-=]?\s*(\d{2,3}(?:\.\d+)?)\s*(?:°?\s*([FCfc])\b)?",
        text,
        re.I,
    )
    if temp_match and "temp" not in seen:
        t_val = float(temp_match.group(1))
        unit_char = (temp_match.group(2) or "").upper()
        if not unit_char:
            unit_char = "F" if t_val >= 85 else "C"
        if (unit_char == "F" and 90 <= t_val <= 110) or (unit_char == "C" and 32 <= t_val <= 43):
            is_high = (unit_char == "F" and t_val >= 100.4) or (unit_char == "C" and t_val >= 38.0)
            is_low = (unit_char == "F" and t_val < 96.5) or (unit_char == "C" and t_val < 35.8)
            if is_high:
                status, label = "ABNORMAL", "above"
                note = f"Body temperature ({t_val}°{unit_char}) indicates fever."
            elif is_low:
                status, label = "ABNORMAL", "below"
                note = f"Body temperature ({t_val}°{unit_char}) is lower than normal."
            else:
                status, label = "NORMAL", "normal"
                note = f"Body temperature ({t_val}°{unit_char}) is within the normal range."
            vitals.append({
                "name": "Temperature",
                "value": str(t_val),
                "unit": f"°{unit_char}",
                "status": status,
                "direction": label,
                "explanation": note,
            })
            seen.add("temp")

    # SpO2 / Oxygen Saturation
    spo2_match = re.search(
        r"\b(?:spo2|oxygen\s*saturation|o2\s*sat)\s*[:\-=]?\s*(\d{2,3})\s*%?",
        text,
        re.I,
    )
    if spo2_match and "spo2" not in seen:
        sp_v = int(spo2_match.group(1))
        if 50 <= sp_v <= 100:
            if sp_v < 95:
                status, label = "ABNORMAL", "below"
                note = "Oxygen saturation is below the typical normal range (95–100%)."
            else:
                status, label = "NORMAL", "normal"
                note = "Oxygen saturation is within the typical normal range (95–100%)."
            vitals.append({
                "name": "SpO2 (Oxygen Saturation)",
                "value": str(sp_v),
                "unit": "%",
                "status": status,
                "direction": label,
                "explanation": note,
            })
            seen.add("spo2")

    # Respiratory Rate
    rr_match = re.search(
        r"\b(?:resp(?:iratory)?\s*rate|r\.?r\.?)\s*[:\-=]?\s*(\d{1,2})\s*(?:/min|breaths?\s*/?\s*min)?",
        text,
        re.I,
    )
    if rr_match and "rr" not in seen:
        rr_v = int(rr_match.group(1))
        if 5 <= rr_v <= 60:
            if rr_v > 20:
                status, label = "ABNORMAL", "above"
                note = "Respiratory rate is faster than the typical resting adult range (12–20 breaths/min)."
            elif rr_v < 12:
                status, label = "ABNORMAL", "below"
                note = "Respiratory rate is slower than the typical resting adult range (12–20 breaths/min)."
            else:
                status, label = "NORMAL", "normal"
                note = "Respiratory rate is within the typical resting adult range (12–20 breaths/min)."
            vitals.append({
                "name": "Respiratory Rate",
                "value": str(rr_v),
                "unit": "breaths/min",
                "status": status,
                "direction": label,
                "explanation": note,
            })
            seen.add("rr")

    return vitals


def _plain_concern_for_finding(test_name: str, direction: str) -> Optional[str]:
    """Return a cautious, non-diagnostic plain-language explanation of possible health concerns."""
    name = (test_name or "").lower()
    is_high = direction in ("above", "elevated", "borderline high")
    is_low = direction == "below" or direction == "low"

    if any(k in name for k in ("haemoglobin", "hemoglobin", "hgb", "hb")):
        if is_low:
            return "Low hemoglobin can be associated with anemia or reduced oxygen-carrying capacity, which may cause fatigue or weakness."
        if is_high:
            return "Elevated hemoglobin can sometimes be related to dehydration or other factors that increase red blood cell concentration."
    if any(k in name for k in ("glucose", "blood sugar", "fasting", "hba1c", "ppbs", "rbs")):
        if is_high:
            return "Elevated blood sugar or HbA1c levels may point toward poor blood sugar regulation or increased diabetes risk."
        if is_low:
            return "Low blood sugar (hypoglycemia) can cause dizziness, shakiness, or fatigue and should be reviewed carefully."
    if any(k in name for k in ("cholesterol", "ldl", "triglyceride")):
        if is_high:
            return "Higher cholesterol, LDL, or triglyceride levels can increase long-term cardiovascular risk if sustained over time."
    if "hdl" in name and is_low:
        return "Lower HDL ('good') cholesterol may reduce natural protection against heart and blood vessel disease."
    if any(k in name for k in ("creatinine", "urea", "bun", "egfr")):
        if is_high or ("egfr" in name and is_low):
            return "Changes in kidney markers (creatinine, urea, or eGFR) may suggest reduced kidney filtration efficiency or dehydration."
    if any(k in name for k in ("sgpt", "alt", "sgot", "ast", "bilirubin", "alp", "ggt")):
        if is_high:
            return "Elevated liver enzymes or bilirubin may indicate liver stress, inflammation, or bile duct irritation."
    if "tsh" in name:
        if is_high:
            return "An elevated TSH level can be associated with an underactive thyroid (hypothyroidism), which may affect energy and metabolism."
        if is_low:
            return "A low TSH level can be associated with an overactive thyroid (hyperthyroidism)."
    if any(k in name for k in ("wbc", "leucocyte", "leukocyte", "tlc")):
        if is_high:
            return "A high white blood cell count commonly reflects the body responding to infection or inflammation."
        if is_low:
            return "A low white blood cell count may reduce immune defense and warrants follow-up with a doctor."
    if "platelet" in name:
        if is_low:
            return "Low platelet levels can increase bruising or bleeding risk and should be evaluated by a physician."
        if is_high:
            return "High platelet levels can be reactive to inflammation or iron deficiency, or occasionally require blood evaluation."
    if "blood pressure" in name:
        if is_high:
            return "Persistently elevated blood pressure increases strain on the heart and blood vessels over time."
        if is_low:
            return "Low blood pressure can sometimes cause dizziness, lightheadedness, or fainting."
    if "spo2" in name or "oxygen" in name:
        if is_low:
            return "Lower oxygen saturation (SpO2) may indicate reduced oxygen delivery and can require prompt medical assessment."
    return None


def _call_medical_ai(
    lab_results: List[Dict[str, Any]],
    vitals: List[Dict[str, Any]],
    sections: Dict[str, Any],
    scrubbed_text: str,
    settings: Optional[Dict[str, Any]] = None,
) -> Optional[Dict[str, Any]]:
    """Invoke configured AI provider (Gemini, OpenAI, or Ollama) with the strict medical-only prompt."""
    payload_data = {
        "lab_results": [
            {
                "test": r.get("test_name"),
                "value": f"{r.get('value_raw')} {r.get('unit') or ''}".strip(),
                "reference_range": r.get("ref_range_raw"),
                "status": r.get("status_label"),
                "direction": r.get("direction"),
            }
            for r in lab_results[:30]
        ],
        "vital_signs": [
            {
                "name": v["name"],
                "value": f"{v['value']} {v['unit']}".strip(),
                "status": v["status"],
                "note": v["explanation"],
            }
            for v in vitals
        ],
        "clinical_findings": [f.get("text") for f in (sections.get("findings") or [])[:10]],
        "impressions": [i.get("text") for i in (sections.get("impressions") or [])[:5]],
        "negations": [n.get("line") for n in (sections.get("negations") or [])[:8]],
        "urgent_notices": [u.get("text") for u in (sections.get("urgent_notices") or [])[:5]],
        "medical_text_excerpt": neutralize_prompt_injection(scrubbed_text)[:3500],
    }

    user_prompt = (
        f"{MEDICAL_ONLY_SYSTEM_PROMPT}\n\n"
        f"MEDICAL DATA TO ANALYZE:\n{json.dumps(payload_data, ensure_ascii=False)}"
    )

    provider_pref = Config.AI_PROVIDER
    has_gemini = bool(Config.GEMINI_API_KEY.strip())
    has_openai = bool(Config.OPENAI_API_KEY.strip())
    ollama_enabled = Config.OLLAMA_ENABLED and (not settings or settings.get("ollama_enabled", True))

    providers_to_try: List[str] = []
    if provider_pref == "gemini" and has_gemini:
        providers_to_try = ["gemini"]
    elif provider_pref == "openai" and has_openai:
        providers_to_try = ["openai"]
    elif provider_pref == "ollama" and ollama_enabled:
        providers_to_try = ["ollama"]
    else:
        if has_gemini:
            providers_to_try.append("gemini")
        if has_openai:
            providers_to_try.append("openai")
        if ollama_enabled:
            providers_to_try.append("ollama")

    for prov in providers_to_try:
        try:
            raw_json = None
            if prov == "gemini":
                resp = requests.post(
                    f"https://generativelanguage.googleapis.com/v1beta/models/{Config.GEMINI_MODEL}:generateContent?key={Config.GEMINI_API_KEY}",
                    json={
                        "contents": [{"parts": [{"text": user_prompt}]}],
                        "generationConfig": {"responseMimeType": "application/json", "temperature": 0.2},
                    },
                    timeout=25,
                )
                if resp.status_code == 200:
                    raw_json = resp.json()["candidates"][0]["content"]["parts"][0]["text"]
            elif prov == "openai":
                resp = requests.post(
                    "https://api.openai.com/v1/chat/completions",
                    headers={
                        "Authorization": f"Bearer {Config.OPENAI_API_KEY}",
                        "Content-Type": "application/json",
                    },
                    json={
                        "model": Config.OPENAI_MODEL,
                        "messages": [
                            {"role": "system", "content": MEDICAL_ONLY_SYSTEM_PROMPT},
                            {"role": "user", "content": f"MEDICAL DATA TO ANALYZE:\n{json.dumps(payload_data, ensure_ascii=False)}"},
                        ],
                        "response_format": {"type": "json_object"},
                        "temperature": 0.2,
                    },
                    timeout=25,
                )
                if resp.status_code == 200:
                    raw_json = resp.json()["choices"][0]["message"]["content"]
            elif prov == "ollama":
                model = (settings or {}).get("ollama_model") or Config.OLLAMA_MODEL
                resp = requests.post(
                    f"{Config.OLLAMA_BASE_URL.rstrip('/')}/api/generate",
                    json={"model": model, "prompt": user_prompt, "stream": False, "format": "json"},
                    timeout=20,
                )
                if resp.status_code == 200:
                    raw_json = resp.json().get("response", "")

            if raw_json:
                parsed = json.loads(raw_json)
                if isinstance(parsed.get("overall_health_assessment"), str) and parsed["overall_health_assessment"].strip():
                    return {
                        "provider": prov,
                        "overall_health_assessment": parsed["overall_health_assessment"].strip(),
                        "normal_findings": [str(x).strip() for x in (parsed.get("normal_findings") or []) if str(x).strip()],
                        "abnormal_findings": [str(x).strip() for x in (parsed.get("abnormal_findings") or []) if str(x).strip()],
                        "medical_concerns": [str(x).strip() for x in (parsed.get("medical_concerns") or []) if str(x).strip()],
                        "recommendations": [str(x).strip() for x in (parsed.get("recommendations") or []) if str(x).strip()],
                        "doctor_consultation_advice": str(parsed.get("doctor_consultation_advice") or "").strip(),
                    }
        except Exception:
            continue
    return None


def build_medical_only_analysis(
    lab_results: List[Dict[str, Any]],
    sections: Dict[str, Any],
    combined_text: str,
    settings: Optional[Dict[str, Any]] = None,
    use_ai: bool = True,
) -> Dict[str, Any]:
    """
    Generate STRICTLY medical-only analysis with the exact 6 required sections:
      - Overall Health Assessment
      - Normal Findings
      - Abnormal Findings
      - Medical Concerns
      - Recommendations
      - Doctor Consultation Advice
    Never includes patient name/age/gender/ID, doctor/hospital name, dates, filename, metadata, or raw OCR text.
    """
    scrubbed = strip_non_medical_details(combined_text)
    vitals = extract_vital_signs(scrubbed)

    normal_findings: List[str] = []
    abnormal_findings: List[str] = []
    medical_concerns: List[str] = []
    recommendations: List[str] = []

    within_labs = [r for r in lab_results if r.get("status_label") == "GREEN"]
    critical_labs = [r for r in lab_results if r.get("status_label") == "RED"]
    flagged_labs = [r for r in lab_results if r.get("status_label") == "AMBER"]
    findings_lines = sections.get("findings") or []
    impressions = sections.get("impressions") or []
    negations = sections.get("negations") or []
    urgent_notices = sections.get("urgent_notices") or []

    has_sufficient_data = bool(
        lab_results
        or vitals
        or findings_lines
        or impressions
        or negations
        or urgent_notices
    )

    if not has_sufficient_data:
        return {
            "has_sufficient_medical_data": False,
            "mode": "insufficient_data",
            "mode_label": "Medical Analysis — Insufficient Medical Data",
            "overall_health_assessment": (
                "The uploaded file does not contain sufficient readable medical test values, vital signs, "
                "or clinical findings to perform a reliable medical analysis. Please upload a clear medical "
                "report showing laboratory results, vital signs, or clinical observations."
            ),
            "normal_findings": [],
            "abnormal_findings": [],
            "medical_concerns": [
                "Insufficient readable medical information is available to identify potential health concerns."
            ],
            "recommendations": [
                "Upload a clearer, well-lit image or digital PDF containing visible medical results and reference ranges.",
                "Ensure the file is an actual medical report rather than a cropped section or non-medical image.",
            ],
            "doctor_consultation_advice": (
                "If you have symptoms or questions about your health, please share the original complete report directly with a qualified healthcare professional."
            ),
            "vitals": [],
            "disclaimer": EDUCATIONAL_DISCLAIMER,
        }

    # Try AI-powered medical-only analysis first when configured
    if use_ai:
        ai_res = _call_medical_ai(lab_results, vitals, sections, scrubbed, settings=settings)
        if ai_res:
            return {
                "has_sufficient_medical_data": True,
                "mode": f"ai_{ai_res['provider']}",
                "mode_label": f"AI Medical Analysis ({ai_res['provider'].capitalize()})",
                "overall_health_assessment": ai_res["overall_health_assessment"],
                "normal_findings": ai_res["normal_findings"],
                "abnormal_findings": ai_res["abnormal_findings"],
                "medical_concerns": ai_res["medical_concerns"],
                "recommendations": ai_res["recommendations"],
                "doctor_consultation_advice": ai_res["doctor_consultation_advice"],
                "vitals": vitals,
                "disclaimer": EDUCATIONAL_DISCLAIMER,
            }

    # Deterministic, source-grounded medical-only analysis (zero fabrication)
    for r in within_labs:
        ref = f" (reference range: {r['ref_range_raw']})" if r.get("ref_range_raw") else ""
        normal_findings.append(
            f"{r['test_name']}: {r['value_raw']} {r.get('unit') or ''}{ref} — within the expected range."
        )

    for v in vitals:
        if v["status"] == "NORMAL":
            normal_findings.append(f"{v['name']}: {v['value']} {v['unit']} — {v['explanation']}")
        else:
            abnormal_findings.append(f"{v['name']}: {v['value']} {v['unit']} ({v['direction']}) — {v['explanation']}")
            concern = _plain_concern_for_finding(v["name"], v["direction"])
            if concern and concern not in medical_concerns:
                medical_concerns.append(concern)

    for neg in negations[:6]:
        line_clean = strip_non_medical_details(neg.get("line") or "").strip()
        if line_clean:
            normal_findings.append(f"Reassuring finding: {line_clean}")

    for r in critical_labs:
        ref = f" (reference range: {r['ref_range_raw']})" if r.get("ref_range_raw") else ""
        entry = find_term_entry(r.get("normalized_name") or r["test_name"])
        meaning = entry["en"]["meaning"] if entry else ""
        abnormal_findings.append(
            f"[Requires Prompt Attention] {r['test_name']}: {r['value_raw']} {r.get('unit') or ''}{ref} — flagged as critical. {meaning}".strip()
        )
        concern = _plain_concern_for_finding(r["test_name"], r.get("direction") or "above")
        if concern and concern not in medical_concerns:
            medical_concerns.append(concern)

    for r in flagged_labs:
        ref = f" (reference range: {r['ref_range_raw']})" if r.get("ref_range_raw") else ""
        entry = find_term_entry(r.get("normalized_name") or r["test_name"])
        meaning = entry["en"]["meaning"] if entry else ""
        direction_txt = "above" if r.get("direction") == "above" else "below"
        abnormal_findings.append(
            f"{r['test_name']}: {r['value_raw']} {r.get('unit') or ''}{ref} — {direction_txt} the reference range. {meaning}".strip()
        )
        concern = _plain_concern_for_finding(r["test_name"], direction_txt)
        if concern and concern not in medical_concerns:
            medical_concerns.append(concern)

    for u in urgent_notices[:4]:
        u_clean = strip_non_medical_details(u.get("text") or "").strip()
        if u_clean:
            abnormal_findings.append(f"[Urgent Clinical Notice] {u_clean}")

    if not abnormal_findings and findings_lines:
        for f in findings_lines[:4]:
            f_clean = strip_non_medical_details(f.get("text") or "").strip()
            if f_clean and not re.search(r"\b(normal|unremarkable|no evidence|negative)\b", f_clean, re.I):
                abnormal_findings.append(f_clean)

    # Overall Health Assessment
    total_abnormal_vitals = sum(1 for v in vitals if v["status"] != "NORMAL")
    total_abnormal = len(critical_labs) + len(flagged_labs) + total_abnormal_vitals + len(urgent_notices)
    if critical_labs or urgent_notices:
        overall = (
            f"This medical analysis identified {len(critical_labs) + len(urgent_notices)} critical or urgent finding(s) "
            f"and {len(flagged_labs) + total_abnormal_vitals} additional out-of-range result(s) that warrant prompt review by a doctor."
        )
    elif total_abnormal > 0:
        overall = (
            f"Most measured findings are useful indicators of current health status: {len(normal_findings)} normal finding(s) "
            f"and {total_abnormal} finding(s) outside typical reference ranges were identified. "
            "These out-of-range findings should be reviewed in context with your symptoms and overall health."
        )
    elif impressions:
        imp_clean = " ".join(strip_non_medical_details(i.get("text") or "") for i in impressions[:2]).strip()
        overall = (
            f"Based on the available clinical observations: {imp_clean} "
            "No out-of-range numerical lab values or abnormal vital signs were identified."
        )
    else:
        overall = (
            f"All {len(normal_findings)} identifiable medical parameter(s) fall within the printed or typical reference ranges. "
            "No abnormal values or critical medical flags were detected."
        )

    # Medical Concerns fallback
    if not medical_concerns:
        if total_abnormal > 0:
            medical_concerns.append(
                "One or more values are outside the typical reference range. Isolated abnormalities can be caused by temporary factors, hydration, diet, medications, or underlying conditions and cannot be diagnosed from a single report alone."
            )
        else:
            medical_concerns.append(
                "No immediate abnormal patterns or concerning out-of-range values were identified from the available medical findings."
            )

    # Recommendations
    if critical_labs or urgent_notices:
        recommendations.append("Seek prompt medical evaluation regarding the critical or urgently flagged findings.")
    if flagged_labs or total_abnormal_vitals:
        recommendations.append("Discuss each out-of-range result with your physician to determine if repeat testing or further evaluation is needed.")
    if any(r.get("needs_verification") for r in lab_results):
        recommendations.append("Double-check any borderline or unclear printed numbers against the original report before making decisions.")
    recommendations.append("Track your symptoms, medications, and lifestyle factors to share with your healthcare provider.")
    if not (critical_labs or flagged_labs or total_abnormal_vitals):
        recommendations.append("Continue routine preventive checkups and maintain balanced nutrition, hydration, sleep, and physical activity.")

    # Doctor Consultation Advice
    if critical_labs or urgent_notices:
        doctor_advice = (
            "Please contact a qualified doctor promptly—or seek urgent medical care if you are experiencing concerning symptoms—"
            "because the report includes critical or urgent clinical flags."
        )
    elif total_abnormal > 0:
        doctor_advice = (
            "Schedule a follow-up consultation with your healthcare provider to review the abnormal findings alongside your medical history and physical examination. "
            "Do not start, stop, or change any medication without a doctor's guidance."
        )
    else:
        doctor_advice = (
            "Even when results appear within range, routine review with your doctor is helpful if you are experiencing any ongoing symptoms."
        )

    return {
        "has_sufficient_medical_data": True,
        "mode": "medical_rule_based",
        "mode_label": "Structured Medical Analysis Engine",
        "overall_health_assessment": overall,
        "normal_findings": normal_findings,
        "abnormal_findings": abnormal_findings,
        "medical_concerns": medical_concerns,
        "recommendations": recommendations,
        "doctor_consultation_advice": doctor_advice,
        "vitals": vitals,
        "disclaimer": EDUCATIONAL_DISCLAIMER,
    }

