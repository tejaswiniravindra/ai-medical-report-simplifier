@echo off
title AMRS - Dependency Check
echo ==================================================
echo   AMRS - AI Medical Report Simplifier
echo   Dependency Verification
echo ==================================================
echo.

echo [1/4] Checking Python...
python --version
if errorlevel 1 (
    echo [MISSING] Python 3.10+ not found in PATH.
) else (
    echo [OK] Python detected.
)
echo.

echo [2/4] Checking Node.js and npm...
node --version
npm --version
echo.

echo [3/4] Checking Tesseract OCR...
where tesseract >nul 2>&1
if %errorlevel%==0 (
    tesseract --version
) else if exist "C:\Program Files\Tesseract-OCR\tesseract.exe" (
    "C:\Program Files\Tesseract-OCR\tesseract.exe" --version
) else (
    echo [MISSING] Tesseract OCR not detected. Install via: winget install UB-Mannheim.TesseractOCR
)
if exist "backend\tessdata\eng.traineddata" echo [OK] eng.traineddata present
if exist "backend\tessdata\kan.traineddata" echo [OK] kan.traineddata present
if exist "backend\tessdata\hin.traineddata" echo [OK] hin.traineddata present
echo.

echo [4/4] Checking Optional Local Ollama LLM...
where ollama >nul 2>&1
if %errorlevel%==0 (
    ollama --version
) else (
    echo [INFO] Ollama not installed. AMRS will use its built-in rule-based medical explanation engine.
)
echo.
pause

