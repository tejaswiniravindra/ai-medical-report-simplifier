import json
from pathlib import Path
from typing import Dict, Any, List
from PIL import Image, ImageDraw, ImageFont
import pymupdf
from backend.app.config import Config


SAMPLE_DEFINITIONS: List[Dict[str, Any]] = [
    {
        "filename": "CBC_Report.pdf",
        "title": "Complete Blood Count (CBC) — Fictional Sample",
        "category": "Complete Blood Count",
        "lang": "en",
        "pages": [
            """FICTIONAL SAMPLE REPORT - FOR EDUCATIONAL DEMONSTRATION ONLY
City Clinical Diagnostics Lab | Report Date: 14-Nov-2026
Patient Name: Aarav Sharma (Fictional) | Age/Sex: 34 Y / Male | UHID: FICT-1001
INVESTIGATION: COMPLETE BLOOD COUNT (CBC)

Haemoglobin 10.8 g/dL LOW 13.0 - 17.0 g/dL
RBC Count 4.10 mill/cumm LOW 4.50 - 5.90 mill/cumm
WBC Count 12400 /cumm HIGH 4000 - 11000 /cumm
Platelet Count 125000 /cumm LOW 150000 - 450000 /cumm
Haematocrit (PCV) 34.2 % LOW 40.0 - 50.0 %
MCV 76.5 fL LOW 80.0 - 100.0 fL
MCH 26.3 pg LOW 27.0 - 32.0 pg
Neutrophils 74 % 40 - 75 %
Lymphocytes 20 % 20 - 45 %
ESR 28 mm/hr HIGH 0 - 15 mm/hr

Findings: Peripheral blood smear shows mild microcytic hypochromic red cells and mild thrombocytopenia.
Impression: Reduced haemoglobin and platelets with mildly elevated WBC count; clinical correlation advised."""
        ],
        "expected": {"Haemoglobin": "10.8", "Platelet Count": "125000", "MCV": "76.5"},
    },
    {
        "filename": "Thyroid_Profile.pdf",
        "title": "Thyroid Profile (TFT) — Fictional Sample",
        "category": "Thyroid Profile",
        "lang": "en",
        "pages": [
            """FICTIONAL SAMPLE REPORT - FOR EDUCATIONAL DEMONSTRATION ONLY
Metro Endocrine Lab | Report Date: 18-Nov-2026
Patient Name: Meera Nair (Fictional) | Age/Sex: 29 Y / Female
INVESTIGATION: THYROID FUNCTION PROFILE

TSH 8.45 mIU/mL HIGH 0.40 - 4.50 mIU/mL
T3 (Triiodothyronine) 1.05 ng/mL 0.80 - 2.00 ng/mL
T4 (Thyroxine) 6.40 ug/dL 4.50 - 12.00 ug/dL
Anti-TPO Antibodies 68.5 IU/mL HIGH < 35.0 IU/mL

Impression: Elevated TSH with T3 and T4 within printed range (pattern consistent with subclinical hypothyroidism). Follow-up with clinician advised."""
        ],
        "expected": {"TSH": "8.45", "T4": "6.40"},
    },
    {
        "filename": "Liver_Function_Test.pdf",
        "title": "Liver Function Test (LFT) — Fictional Sample",
        "category": "Liver Function Test",
        "lang": "en",
        "pages": [
            """FICTIONAL SAMPLE REPORT - FOR EDUCATIONAL DEMONSTRATION ONLY
Horizon Biochemistry Centre | Report Date: 21-Nov-2026
Patient Name: Rohan Verma (Fictional) | Age/Sex: 42 Y / Male
INVESTIGATION: LIVER FUNCTION TEST (LFT)

Total Bilirubin 1.65 mg/dL HIGH 0.20 - 1.20 mg/dL
Direct Bilirubin 0.45 mg/dL HIGH 0.00 - 0.30 mg/dL
Indirect Bilirubin 1.20 mg/dL HIGH 0.20 - 0.80 mg/dL
ALT (SGPT) 78 U/L HIGH 7 - 56 U/L
AST (SGOT) 64 U/L HIGH 10 - 40 U/L
Alkaline Phosphatase (ALP) 112 U/L 44 - 147 U/L
GGT 52 U/L 8 - 61 U/L
Albumin 4.2 g/dL 3.5 - 5.0 g/dL
Total Protein 7.1 g/dL 6.0 - 8.3 g/dL

Impression: Mildly elevated liver transaminases (ALT, AST) and bilirubin. Recommend correlation with ultrasound and clinician review."""
        ],
        "expected": {"Total Bilirubin": "1.65", "ALT (SGPT)": "78"},
    },
    {
        "filename": "Kidney_Function_Test.pdf",
        "title": "Kidney Function Test (KFT) — Fictional Sample",
        "category": "Kidney Function Test",
        "lang": "en",
        "pages": [
            """FICTIONAL SAMPLE REPORT - FOR EDUCATIONAL DEMONSTRATION ONLY
Apex Renal Diagnostics | Report Date: 22-Nov-2026
Patient Name: Kavitha Rao (Fictional) | Age/Sex: 51 Y / Female
INVESTIGATION: KIDNEY FUNCTION TEST (RFT / KFT)

Creatinine 1.62 mg/dL HIGH 0.60 - 1.20 mg/dL
Blood Urea 48.0 mg/dL HIGH 15.0 - 40.0 mg/dL
Uric Acid 7.8 mg/dL HIGH 2.5 - 6.0 mg/dL
eGFR 39 mL/min/1.73m2 LOW > 60 mL/min/1.73m2
Sodium 138 mEq/L 135 - 145 mEq/L
Potassium 5.8 mEq/L CRITICAL 3.5 - 5.1 mEq/L
Chloride 102 mEq/L 98 - 107 mEq/L

Note: Potassium 5.8 mEq/L is flagged as a critical value; urgent clinician review advised."""
        ],
        "expected": {"Creatinine": "1.62", "Potassium": "5.8"},
    },
    {
        "filename": "Blood_Sugar_Report.pdf",
        "title": "Blood Sugar & HbA1c Report — Fictional Sample",
        "category": "Blood Sugar Report",
        "lang": "en",
        "pages": [
            """FICTIONAL SAMPLE REPORT - FOR EDUCATIONAL DEMONSTRATION ONLY
Sunrise Pathology Lab | Report Date: 25-Nov-2026
Patient Name: Vikram Hegde (Fictional) | Age/Sex: 46 Y / Male
INVESTIGATION: BLOOD SUGAR PROFILE

Fasting Blood Sugar 156 mg/dL HIGH 70 - 100 mg/dL
Postprandial Blood Sugar 224 mg/dL HIGH < 140 mg/dL
HbA1c 7.9 % HIGH 4.0 - 5.6 %
Urine Sugar Present

Impression: Elevated fasting, post-meal glucose and HbA1c indicating hyperglycaemia. Clinical follow-up recommended."""
        ],
        "expected": {"Fasting Blood Sugar": "156", "HbA1c": "7.9"},
    },
    {
        "filename": "Lipid_Profile.pdf",
        "title": "Lipid Profile — Fictional Sample",
        "category": "Lipid Profile",
        "lang": "en",
        "pages": [
            """FICTIONAL SAMPLE REPORT - FOR EDUCATIONAL DEMONSTRATION ONLY
CardioCare Diagnostics | Report Date: 26-Nov-2026
Patient Name: Sunita Kulkarni (Fictional) | Age/Sex: 48 Y / Female
INVESTIGATION: FASTING LIPID PROFILE

Total Cholesterol 242 mg/dL HIGH < 200 mg/dL
HDL Cholesterol 38 mg/dL LOW > 40 mg/dL
LDL Cholesterol 158 mg/dL HIGH < 100 mg/dL
VLDL Cholesterol 46 mg/dL HIGH 5 - 30 mg/dL
Triglycerides 230 mg/dL HIGH < 150 mg/dL
Non-HDL Cholesterol 204 mg/dL

Impression: Elevated LDL, total cholesterol and triglycerides with low HDL (dyslipidaemia pattern)."""
        ],
        "expected": {"Total Cholesterol": "242", "LDL Cholesterol": "158"},
    },
    {
        "filename": "Ultrasound_Written_Report.pdf",
        "title": "Abdominal Ultrasound Written Report — Fictional Sample",
        "category": "Ultrasound Written Report",
        "lang": "en",
        "pages": [
            """FICTIONAL SAMPLE REPORT - FOR EDUCATIONAL DEMONSTRATION ONLY
Radiology & Imaging Associates | Report Date: 28-Nov-2026
Patient Name: Deepak Joshi (Fictional) | Age/Sex: 39 Y / Male
STUDY: ULTRASONOGRAPHY (USG) OF ABDOMEN AND PELVIS

Findings:
Liver is mildly enlarged in size measuring 16.2 cm with diffusely increased echogenicity suggestive of Grade I hepatic steatosis (fatty liver). No focal lesion seen.
Gallbladder is well distended; no cholelithiasis or wall thickening. Common bile duct is normal in calibre.
Portal vein is normal.
Spleen is unremarkable in size and echotexture.
Pancreas appears normal.
Both kidneys show normal size, shape, and maintained corticomedullary differentiation. No nephrolithiasis or hydronephrosis.
No free fluid (ascites) noted in the abdomen.
Urinary bladder is unremarkable.

Impression: Grade I fatty liver (hepatic steatosis). Otherwise unremarkable abdominal ultrasound study. Clinical correlation advised."""
        ],
        "expected": {},
    },
    {
        "filename": "MRI_Written_Report.pdf",
        "title": "MRI Brain & Spine Written Report — Fictional Sample",
        "category": "MRI Written Report",
        "lang": "en",
        "pages": [
            """FICTIONAL SAMPLE REPORT - FOR EDUCATIONAL DEMONSTRATION ONLY
NeuroScan MRI Centre | Report Date: 30-Nov-2026
Patient Name: Ananya Deshmukh (Fictional) | Age/Sex: 37 Y / Female
STUDY: MRI BRAIN & LUMBAR SPINE (PLAIN)

Findings:
Brain parenchyma shows normal grey-white matter differentiation. No acute infarct, haemorrhage, or focal lesion detected.
Cerebral ventricles are normal in size and symmetrical. No midline shift.
Mild mucosal thickening noted in the right maxillary sinus (sinusitis).
Lumbar spine demonstrates preserved lumbar lordosis. Small posterior disc bulge at L4-L5 without significant spinal stenosis or spinal cord compression. No evidence of fracture.

Impression: No acute intracranial abnormality. Mild L4-L5 disc bulge without neural compression. Clinical correlation advised."""
        ],
        "expected": {},
    },
    {
        "filename": "Scanned_Blood_Report.jpg",
        "title": "Scanned Blood & Vitamin Report (JPG) — Fictional Sample",
        "category": "Vitamins & Minerals",
        "lang": "en",
        "is_image": True,
        "pages": [
            """FICTIONAL SAMPLE REPORT - SCANNED IMAGE
HealthFirst Diagnostic Lab | Report Date: 02-Dec-2026
Patient: Arjun Mehta (Fictional)

Haemoglobin        11.2  g/dL    LOW   13.0 - 17.0 g/dL
Vitamin D          14.8  ng/mL   LOW   30.0 - 100.0 ng/mL
Vitamin B12        185   pg/mL   LOW   211 - 911 pg/mL
Fasting Blood Sugar 94   mg/dL         70 - 100 mg/dL
TSH                2.45  mIU/mL        0.40 - 4.50 mIU/mL

Impression: Low Vitamin D, Vitamin B12, and mild anaemia."""
        ],
        "expected": {"Vitamin D": "14.8", "Vitamin B12": "185"},
    },
    {
        "filename": "Multi_Page_Medical_Report.pdf",
        "title": "Multi-Page Comprehensive Health Panel — Fictional Sample",
        "category": "Discharge Summary",
        "lang": "en",
        "pages": [
            """FICTIONAL SAMPLE REPORT - PAGE 1 OF 3
National Health Checkup Institute | Report Date: 05-Dec-2026
Patient Name: Priya Nair (Fictional) | Age/Sex: 44 Y / Female
SECTION 1: HAEMATOLOGY & BLOOD SUGAR

Haemoglobin 12.6 g/dL 12.0 - 15.5 g/dL
WBC Count 7200 /cumm 4000 - 11000 /cumm
Platelet Count 245000 /cumm 150000 - 450000 /cumm
Fasting Blood Sugar 112 mg/dL HIGH 70 - 100 mg/dL
HbA1c 6.1 % HIGH 4.0 - 5.6 %
""",
            """FICTIONAL SAMPLE REPORT - PAGE 2 OF 3
SECTION 2: LIVER, KIDNEY & THYROID PROFILE

ALT (SGPT) 32 U/L 7 - 56 U/L
AST (SGOT) 28 U/L 10 - 40 U/L
Total Bilirubin 0.85 mg/dL 0.20 - 1.20 mg/dL
Creatinine 0.88 mg/dL 0.60 - 1.20 mg/dL
TSH 3.10 mIU/mL 0.40 - 4.50 mIU/mL
Vitamin D 19.4 ng/mL LOW 30.0 - 100.0 ng/mL
""",
            """FICTIONAL SAMPLE REPORT - PAGE 3 OF 3
SECTION 3: CHEST X-RAY & SUMMARY IMPRESSION

Findings: Chest X-Ray PA view shows clear lung fields bilaterally. Costophrenic angles are sharp. No pleural effusion or consolidation. Cardiac silhouette is normal (no cardiomegaly). No evidence of fracture.
Impression: Prediabetes range HbA1c and low Vitamin D. Chest X-Ray is unremarkable. Follow-up advised with primary physician."""
        ],
        "expected": {"HbA1c": "6.1", "Vitamin D": "19.4", "Creatinine": "0.88"},
    },
    {
        "filename": "Kannada_Sample_Report.pdf",
        "title": "Kannada Sample Report (ಕನ್ನಡ ಮಾದರಿ ವರದಿ) — Fictional",
        "category": "Complete Blood Count",
        "lang": "kn",
        "pages": [
            """ಕಾಲ್ಪನಿಕ ಮಾದರಿ ವರದಿ (FICTIONAL SAMPLE - KANNADA)
ಬೆಂಗಳೂರು ಆರೋಗ್ಯ ಪ್ರಯೋಗಾಲಯ | Report Date: 08-Dec-2026
ರೋಗಿಯ ಹೆಸರು: ಕಾರ್ತಿಕ್ ಗೌಡ (Fictional)
ಪರೀಕ್ಷೆ: ರಕ್ತ ಮತ್ತು ಸಕ್ಕರೆ ಪರೀಕ್ಷೆ (Blood & Sugar Panel)

Haemoglobin 11.4 g/dL LOW 13.0 - 17.0 g/dL
Fasting Blood Sugar 138 mg/dL HIGH 70 - 100 mg/dL
TSH 5.60 mIU/mL HIGH 0.40 - 4.50 mIU/mL
Creatinine 0.95 mg/dL 0.60 - 1.20 mg/dL

ಸಾರಾಂಶ (Impression): ಹಿಮೋಗ್ಲೋಬಿನ್ ಸ್ವಲ್ಪ ಕಡಿಮೆಯಿದೆ ಮತ್ತು ರಕ್ತದ ಸಕ್ಕರೆ ಹಾಗೂ TSH ಮಟ್ಟ ಸ್ವಲ್ಪ ಹೆಚ್ಚಾಗಿದೆ. ವೈದ್ಯರೊಂದಿಗೆ ಸಮಾಲೋಚಿಸಿ."""
        ],
        "expected": {"Haemoglobin": "11.4", "TSH": "5.60"},
    },
    {
        "filename": "Hindi_Sample_Report.pdf",
        "title": "Hindi Sample Report (हिन्दी नमूना रिपोर्ट) — Fictional",
        "category": "Complete Blood Count",
        "lang": "hi",
        "pages": [
            """काल्पनिक नमूना रिपोर्ट (FICTIONAL SAMPLE - HINDI)
नवजीवन डायग्नोस्टिक लैब | Report Date: 10-Dec-2026
मरीज़ का नाम: राजेश गुप्ता (Fictional)
जांच: रक्त और लिपिड प्रोफाइल (Blood & Lipid Profile)

Haemoglobin 13.8 g/dL 13.0 - 17.0 g/dL
Total Cholesterol 228 mg/dL HIGH < 200 mg/dL
Triglycerides 195 mg/dL HIGH < 150 mg/dL
HbA1c 6.8 % HIGH 4.0 - 5.6 %
Creatinine 1.02 mg/dL 0.60 - 1.20 mg/dL

निष्कर्ष (Impression): कोलेस्ट्रॉल, ट्राइग्लिसराइड्स और HbA1c सामान्य सीमा से अधिक हैं। कृपया चिकित्सक से परामर्श लें।"""
        ],
        "expected": {"Total Cholesterol": "228", "HbA1c": "6.8"},
    },
]


def _render_pdf_from_text_pages(pages: List[str], out_path: Path, lang: str = "en") -> None:
    dirs = [str(Config.FONTS_DIR)]
    win_fonts = Path(r"C:\Windows\Fonts")
    if win_fonts.exists():
        dirs.append(str(win_fonts))
    archive = pymupdf.Archive(dirs)

    font_css = ""
    for fname, fam in [
        ("Inter-Regular.ttf", "InterLocal"),
        ("Nirmala.ttc", "NirmalaUI"),
        ("NotoSansKannada-Regular.ttf", "NotoKannada"),
        ("NotoSansDevanagari-Regular.ttf", "NotoDevanagari"),
    ]:
        if (Config.FONTS_DIR / fname).exists() or (win_fonts / fname).exists():
            font_css += f"@font-face {{ font-family: '{fam}'; src: url('{fname}'); }}\n"

    writer = pymupdf.DocumentWriter(str(out_path))
    mediabox = pymupdf.paper_rect("a4")
    where = mediabox + (42, 42, -42, -42)

    for page_text in pages:
        import html
        lines_html = "<br/>".join(html.escape(ln) for ln in page_text.strip().splitlines())
        html_doc = f"""
        <html><head><style>
        {font_css}
        body {{
          font-family: 'InterLocal', 'NirmalaUI', 'NotoKannada', 'NotoDevanagari', sans-serif;
          font-size: 10.5pt;
          line-height: 1.55;
          color: #0F172A;
        }}
        .box {{
          border: 1px solid #CBD5E1;
          padding: 16px;
          border-radius: 6px;
          background: #FFFFFF;
        }}
        </style></head>
        <body><div class="box">{lines_html}</div></body></html>
        """
        story = pymupdf.Story(html=html_doc, archive=archive)
        device = writer.begin_page(mediabox)
        story.place(where)
        story.draw(device, None)
        writer.end_page()
    writer.close()


def _render_jpg_from_text(text: str, out_path: Path) -> None:
    img = Image.new("RGB", (1400, 1000), color=(250, 252, 255))
    draw = ImageDraw.Draw(img)
    font_path = Path(r"C:\Windows\Fonts\consola.ttf")
    if not font_path.exists():
        font_path = Path(r"C:\Windows\Fonts\arial.ttf")
    try:
        font = ImageFont.truetype(str(font_path), 24)
    except Exception:
        font = ImageFont.load_default()

    draw.rectangle([(30, 30), (1370, 970)], outline=(180, 195, 215), width=2)
    y = 60
    for line in text.strip().splitlines():
        draw.text((60, y), line, fill=(15, 23, 42), font=font)
        y += 42
    img.save(str(out_path), format="JPEG", quality=92)


def generate_all_sample_reports(force: bool = False) -> List[Dict[str, Any]]:
    Config.SAMPLE_REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    manifest = []
    for item in SAMPLE_DEFINITIONS:
        out_path = Config.SAMPLE_REPORTS_DIR / item["filename"]
        if force or not out_path.exists():
            if item.get("is_image"):
                _render_jpg_from_text(item["pages"][0], out_path)
            else:
                _render_pdf_from_text_pages(item["pages"], out_path, lang=item.get("lang", "en"))
        manifest.append(
            {
                "filename": item["filename"],
                "title": item["title"],
                "category": item["category"],
                "language": item.get("lang", "en"),
                "file_size": out_path.stat().st_size if out_path.exists() else 0,
                "expected": item.get("expected", {}),
            }
        )
    manifest_path = Config.SAMPLE_REPORTS_DIR / "expected_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest
