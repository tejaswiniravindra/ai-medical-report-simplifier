# AMRS — AI Medical Report Simplifier

**Tagline:** *Complex Reports. Simple Understanding.*  
**Category:** Artificial Intelligence + Natural Language Processing + Healthcare + OCR + Full-Stack Web Development

> **Educational Use Disclaimer:** This application helps explain medical reports for educational purposes. It does not provide a diagnosis or replace professional medical advice.

---

## Key Capabilities

1. **Cinematic 3D Scroll-Driven Experience (`React Three Fiber` + `GSAP ScrollTrigger` + `Lenis`):**
   - Dark navy loading intro with horizontal cyan ECG line transitioning into the AMRS logo.
   - Interactive 3D Hero with translucent procedural human anatomy (brain, thyroid, beating heart, breathing lungs, liver, kidneys, skeleton, flowing instanced blood cells, scanning ring).
   - 7 continuous scroll-driven WebGL camera transitions: *Human Body → Blood Vessel Interior → 3D Medical Documents → AI Medical Scanner → Original vs Simple Panels → Multilingual Soundwave → Dashboard Portal*.
   - **Skip 3D Experience** button and **High / Medium / Low** graphics quality settings (with full 2D fallback).

2. **Real Document Extraction & OCR (`PyMuPDF` + `Tesseract OCR` + `OpenCV` + `Pillow`):**
   - Supports digital PDFs, scanned multi-page PDFs, JPG, JPEG, and PNG uploads (up to 20 MB).
   - Validates actual file magic bytes and rejects corrupted, empty, or password-protected PDFs.
   - OpenCV preprocessing: EXIF/OSD orientation correction, deskewing, grayscale conversion, denoising, CLAHE contrast enhancement, sharpening, and blur/resolution warnings.
   - Language packs bundled in `backend/tessdata/`: `eng`, `kan`, `hin`.

3. **Clinical NLP & Reference Range Analysis (`Python` + `Ollama` optional + verified fallback):**
   - Extracts test names, exact decimal values, units, printed reference ranges, lab flags, written findings, impressions, and urgent notices.
   - Strictly classifies results as **GREEN** (within printed range), **AMBER** (above/below printed range), **RED** (marked critical by lab), **GREY** (range unavailable/ambiguous/unit mismatch), or **BLUE** (informational).
   - Preserves medical negations (*"No evidence of fracture"*, *"Negative"*, *"Unremarkable"*) and clinician uncertainty.
   - Optional local LLM enrichment via **Ollama** (`http://localhost:11434`), with full deterministic rule-based & dictionary fallback clearly labeled in the UI.

4. **Multilingual Support (`English`, `ಕನ್ನಡ`, `हिन्दी`) & Local Voice Assistant:**
   - Instant language switching without re-uploading.
   - Preserves numbers, decimal points, units, and reference ranges across translations.
   - On-device speech synthesis (`en-IN`, `kn-IN`, `hi-IN`) using browser Web Speech API and local Windows SAPI5 (`pyttsx3`), strictly refusing silent English fallback when Kannada/Hindi voices are unavailable.

5. **Unique Features:**
   - **Interactive 3D Body Explorer** (rotate 360°, toggle layers, click organs to zoom and view linked report results).
   - **Original vs Simple Split-Screen Reader** with synchronized page navigation, zoom, bounding-box highlighting, and inline OCR value correction.
   - **Ask My Report** grounded Q&A with source page citations.
   - **Report Comparison** across dates with unit-compatibility checking and Recharts trend lines.
   - **Verified Medical Dictionary** (200+ entries with English, Kannada, Hindi, pronunciation, and NIH/WHO/NHS references).
   - **Downloadable Educational PDFs** in English, Kannada, and Hindi via `PyMuPDF Story` (HarfBuzz Indic script shaping) + CSV export.

---

## Project Structure

```
AMRS/
├── frontend/                  # React + TypeScript + Vite + Tailwind + Three.js
│   ├── public/fonts/          # Local Inter, Manrope, Noto Sans Kannada & Devanagari
│   └── src/
│       ├── components/        # Navbar, CinematicIntro, SplitReader, Voice, AskMyReport, AnatomyExplorer
│       ├── scenes/            # Continuous WebGL scroll-driven 3D canvas
│       ├── models/            # Procedural 3D Human Anatomy
│       ├── pages/             # Landing, Upload, Dashboard, Comparison, Dictionary, History, Settings
│       ├── services/          # Typed Flask API client
│       ├── hooks/             # Global AppContext
│       ├── languages/         # English, Kannada, Hindi UI strings
│       └── styles/            # Tailwind + custom font/theme styles
├── backend/
│   ├── tessdata/              # eng, kan, hin Tesseract traineddata
│   └── app/
│       ├── routes/            # Flask REST API (/api/*)
│       ├── database/          # SQLAlchemy + SQLite setup
│       ├── models/            # Report, TestResult, TermExplanation, AppSetting
│       ├── ocr/               # PyMuPDF + OpenCV + Tesseract extraction
│       ├── nlp/               # Medical parser, negation & range classification
│       ├── ai_engine/         # Pipeline orchestrator, rule-based & Ollama explainer, Q&A
│       ├── translation/       # Token-preserving EN/KN/HI translator
│       ├── voice/             # Local SAPI5 TTS engine & voice detection
│       ├── report_generator/  # Indic-shaped PDF & CSV exporter
│       ├── medical_dictionary/# Verified multilingual medical dictionary
│       └── utils/             # Privacy masking, prompt-injection defense, sample generator
├── sample_reports/            # 12 fictional synthetic sample PDFs & JPG + manifest
├── tests/                     # Pytest backend & Playwright E2E test suites
├── docs/                      # Architecture, DB diagram, algorithms & demo guide
├── setup.bat                  # Windows automatic setup script
├── start.bat                  # Windows one-click launcher
└── check_dependencies.bat     # Dependency verification script
```

---

## Windows Setup & Running

1. **Automatic Setup:**
   Run `setup.bat` (installs Python `.venv` dependencies, `frontend/node_modules`, initializes SQLite, and generates the 12 fictional sample reports).
2. **Start Application:**
   Run `start.bat` to launch Flask (`http://localhost:5000`) and Vite (`http://localhost:5173`) and open the browser.
3. **Optional Local AI (Ollama):**
   - Install Ollama from https://ollama.com
   - Pull a lightweight model: `ollama pull llama3.2`
   - Ensure Ollama is running (`ollama serve`). AMRS automatically detects it; when offline, AMRS uses its verified rule-based explanation mode and clearly displays the active mode.
4. **Optional Windows Voice Packs:**
   - Kannada (`kn-IN`) and Hindi (`hi-IN`) audio playback use installed browser or Windows Speech voices. If a voice pack is missing on the machine, AMRS notifies the user rather than speaking English silently.

---

## Limitations & Responsible Design Notes

- **3D Anatomy Model:** Because no third-party licensed clinical GLB mesh is bundled, AMRS uses a custom procedural translucent WebGL human anatomy assembly with accurate relative organ placement. It is strictly an educational illustration.
- **No Independent Diagnosis:** AMRS explains terminology and printed lab ranges; it never diagnoses diseases, prescribes medication, or recommends treatments.
- **Radiology Reports:** Explains written findings and radiologist impressions only; does not analyze raw DICOM/X-ray/MRI scan pixels.

