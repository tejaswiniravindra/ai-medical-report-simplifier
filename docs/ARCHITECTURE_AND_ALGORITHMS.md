# AMRS — Architecture, Database, Algorithms & Demonstration Guide

## 1. System Architecture Diagram

```mermaid
flowchart LR
    User["User Browser (React + Three.js + Lenis + GSAP)"] -->|"REST JSON / Multipart"| API["Flask API (/api/*)"]
    API -->|"Validate & Save"| Storage["Private Local Storage"]
    API -->|"Async Thread"| Pipeline["Analysis Pipeline"]
    Pipeline -->|"Digital PDF / Page PNG"| PyMuPDF["PyMuPDF Extractor"]
    Pipeline -->|"Scanned PDF / JPG / PNG"| OpenCV["OpenCV Preprocess + Tesseract OCR (eng/kan/hin)"]
    PyMuPDF --> NLP["Medical NLP & Range Classifier"]
    OpenCV --> NLP
    NLP -->|"Structured JSON"| Engine["Explainer Engine (Local Ollama LLM or Rule-Based Fallback)"]
    Engine --> Trans["Multilingual Engine (EN / KN / HI)"]
    Engine --> DB[("SQLite Database")]
    API -->|"HarfBuzz Shaping"| PDF["PyMuPDF Story PDF / CSV Exporter"]
    API -->|"SAPI5 Local TTS"| Voice["pyttsx3 / Browser SpeechSynthesis"]
```

---

## 2. Database Schema (SQLite + SQLAlchemy)

```mermaid
erDiagram
    REPORTS ||--o{ TEST_RESULTS : contains
    REPORTS ||--o{ TERM_EXPLANATIONS : explains
    REPORTS {
        string id PK
        string display_name
        string original_filename
        string file_type
        integer file_size
        integer page_count
        string report_date
        string report_category
        string language
        boolean is_saved
        boolean is_sample
        boolean mask_patient_info
        string status
        string progress_stage
        integer progress_percent
        string processing_mode
        text raw_text_json
        text extracted_sections_json
        text summary_json
        text translations_json
        text urgent_notices_json
        datetime created_at
    }
    TEST_RESULTS {
        integer id PK
        string report_id FK
        string test_name
        string normalized_name
        string category
        string body_system
        string value_raw
        float value_numeric
        string comparator
        string unit
        string ref_range_raw
        float ref_low
        float ref_high
        string lab_flag
        string status_label
        string direction
        boolean needs_verification
        float ocr_confidence
        boolean user_corrected
        integer page_number
        text bbox_json
    }
    TERM_EXPLANATIONS {
        integer id PK
        string report_id FK
        string term
        string full_form
        string category
        string body_system
        text simple_meaning
        text purpose
        string reported_value
        string reference_range
        boolean negation_preserved
        text negation_context
        integer page_number
    }
    APP_SETTINGS {
        string key PK
        text value
    }
```

---

## 3. Core Algorithms

### A. Document Extraction & OCR Preprocessing (`backend/app/ocr/extractor.py`)
1. **Magic-byte & structural validation**: Checks `%PDF`, JPEG SOI (`FFD8FF`), PNG header (`89504E47`), checks PDF encryption and page count > 0.
2. **Dual-path extraction**:
   - Digital PDFs: Extracts text spans and scaled bounding boxes directly via `PyMuPDF` (`get_text("dict")`).
   - Scanned PDFs (`< 40` chars digital text) and images: Runs EXIF transpose, Tesseract OSD orientation detection (90°/180°/270°), `cv2.minAreaRect` fine deskewing, Laplacian blur scoring, `fastNlMeansDenoising`, CLAHE local contrast enhancement, and sharpening before `pytesseract.image_to_data` with `eng`/`kan`/`hin`.
   - Tokens with confidence `< 72%` are flagged for user verification.

### B. Medical Value Classification & Negation Preservation (`backend/app/nlp/parser.py`)
1. **Strict Decimal & Unit Preservation**: Extracts numeric strings and units verbatim without rounding.
2. **Unit Compatibility Guard**: Normalizes units into dimensional groups (`g/dL`, `mg/dL`, `mIU/mL`, etc.) and marks `GREY` (*"Reference range unavailable or requires review"*) if printed range units conflict or are missing.
3. **Five-Tier Clinical Classification**:
   - `RED`: Explicitly flagged `CRITICAL` / `PANIC` / `ALERT` by laboratory.
   - `AMBER`: Outside printed lower/upper limit (`< low` or `> high`) or positive qualitative deviation.
   - `GREEN`: Within printed reference range or matching expected negative qualitative result.
   - `BLUE`: Informational qualitative findings.
   - `GREY`: Missing/ambiguous range or incompatible unit.
4. **Negation & Uncertainty Preservation**: Regex patterns detect phrases like *"No evidence of..."*, *"Not detected"*, *"Unremarkable"*, *"Cannot exclude"* and bind them verbatim to term explanations and summaries so negative findings are never inverted.

### C. Token-Protected Multilingual Translation (`backend/app/translation/translator.py`)
- Before any prose translation, numbers, decimal ranges, and clinical units are masked into `__AMRS_n__` tokens and restored afterwards so numerical accuracy is 100% preserved across English, Kannada, and Hindi.

---

## 4. College Project Demonstration Guide

1. **Start the App**: Run `start.bat` (opens `http://localhost:5173`).
2. **Cinematic Intro & 3D Journey**: Watch the ECG-to-AMRS logo reveal, rotate the 3D Hero anatomy model, and scroll through the 7 WebGL scenes (or click **Skip 3D Experience**).
3. **Try Sample Report**: Click **Try Sample Report** on the Hero or visit **Upload Report** to run any of the 12 fictional reports (e.g., `CBC_Report.pdf`, `Kidney_Function_Test.pdf` with a critical Potassium flag, `Scanned_Blood_Report.jpg` via real Tesseract OCR, `Multi_Page_Medical_Report.pdf`, `MRI_Written_Report.pdf`, `Kannada_Sample_Report.pdf`, `Hindi_Sample_Report.pdf`).
4. **Inspect Dashboard & Unique Features**:
   - Review the 8 live summary cards and Recharts graphs.
   - Switch to **Original vs Simple** to see bounding-box highlights and test inline OCR correction.
   - Open **3D Anatomy** to click the Heart, Kidneys, Liver, Thyroid, or Blood System and see linked results.
   - Ask **"Which results are outside the printed range?"** in **Ask My Report**.
   - Switch languages (`EN / ಕನ್ನಡ / हिन्दी`), test **Voice Assistant**, and download the Indic-shaped **PDF** and **CSV**.

