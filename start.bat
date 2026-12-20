@echo off
title AMRS - Starting Application
echo ==================================================
echo   AMRS - AI Medical Report Simplifier
echo   Complex Reports. Simple Understanding.
echo ==================================================
echo.

if not exist ".venv\Scripts\python.exe" (
    echo [ERROR] Virtual environment not found. Please run setup.bat first.
    pause
    exit /b 1
)

echo [*] Starting Flask Backend on http://localhost:5000 ...
start "AMRS Backend" cmd /k "cd /d %~dp0 && .venv\Scripts\python.exe -m backend.app.main"

echo [*] Starting React Frontend on http://localhost:5173 ...
start "AMRS Frontend" cmd /k "cd /d %~dp0frontend && npm run dev"

echo [*] Waiting for Backend and Frontend to become ready...
powershell -NoProfile -Command "
$max = 45;
for ($i=0; $i -lt $max; $i++) {
  try {
    $b = Invoke-WebRequest -Uri 'http://127.0.0.1:5000/api/health' -UseBasicParsing -TimeoutSec 2;
    $f = Invoke-WebRequest -Uri 'http://127.0.0.1:5173' -UseBasicParsing -TimeoutSec 2;
    if ($b.StatusCode -eq 200 -and $f.StatusCode -eq 200) {
      Write-Host '[OK] Both services are online!';
      exit 0
    }
  } catch {}
  Start-Sleep -Seconds 1
}
Write-Host '[ERROR] Timed out waiting for services. Check the Backend/Frontend windows for details.';
exit 1
"
if errorlevel 1 (
    pause
    exit /b 1
)

echo [*] Opening AMRS in browser...
start "" "http://localhost:5173"
echo [OK] AMRS is running.
pause

