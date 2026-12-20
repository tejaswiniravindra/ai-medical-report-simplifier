@echo off
setlocal enabledelayedexpansion
title AMRS - Windows Automatic Setup
echo ==================================================
echo   AMRS - AI Medical Report Simplifier Setup
echo ==================================================
echo.

:: 1. Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH. Please install Python 3.11+ from python.org.
    pause
    exit /b 1
)
for /f "tokens=*" %%i in ('python --version') do echo [OK] %%i

:: 2. Check Node.js and npm
node --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Node.js is not installed. Please install Node.js LTS from nodejs.org.
    pause
    exit /b 1
)
for /f "tokens=*" %%i in ('node --version') do echo [OK] Node.js %%i

:: 3. Create Python virtual environment
if not exist ".venv" (
    echo [*] Creating Python virtual environment...
    python -m venv .venv
) else (
    echo [OK] Virtual environment .venv already exists.
)

:: 4. Install Python dependencies
echo [*] Installing Python dependencies...
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install Python dependencies.
    pause
    exit /b 1
)

:: 5. Install frontend dependencies
echo [*] Installing frontend npm dependencies...
pushd frontend
call npm install --legacy-peer-deps
if errorlevel 1 (
    echo [ERROR] Failed to install frontend dependencies.
    popd
    pause
    exit /b 1
)
popd

:: 6. Detect Tesseract OCR
set TESS_FOUND=0
where tesseract >nul 2>&1 && set TESS_FOUND=1
if exist "C:\Program Files\Tesseract-OCR\tesseract.exe" set TESS_FOUND=1
if "!TESS_FOUND!"=="1" (
    echo [OK] Tesseract OCR detected.
) else (
    echo [WARN] Tesseract OCR not detected. Installing instructions: winget install UB-Mannheim.TesseractOCR
)

:: 7. Check OCR language packs
for %%L in (eng kan hin) do (
    if exist "backend\tessdata\%%L.traineddata" (
        echo [OK] OCR Pack: %%L.traineddata
    ) else (
        echo [WARN] Missing backend\tessdata\%%L.traineddata
    )
)

:: 8. Initialize SQLite & generate sample reports
echo [*] Initializing SQLite database and generating synthetic sample reports...
python -c "from backend.app.database.db import init_db; from backend.app.utils.sample_generator import generate_all_sample_reports; init_db(); m = generate_all_sample_reports(); print('[OK] Database initialized. Sample reports:', len(m))"

:: 9. Check Ollama & TTS
where ollama >nul 2>&1
if errorlevel 1 (
    echo [INFO] Ollama not found - AMRS will run using its verified rule-based fallback.
) else (
    echo [OK] Ollama detected.
)

echo.
echo ==================================================
echo   AMRS Setup Completed! Run start.bat to launch.
echo ==================================================
pause

