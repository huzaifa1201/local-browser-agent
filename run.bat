@echo off
title OpenAgent Browser Suite
echo =======================================================
echo       OPENAGENT BROWSER SUITE - ONE-CLICK LAUNCHER
echo =======================================================
echo.

cd /d "%~dp0"

if not exist ".venv" (
    echo [INFO] First time setup detected. Creating virtual environment...
    python -m venv .venv
    call .venv\Scripts\activate.bat
    echo [INFO] Installing required packages...
    pip install fastapi uvicorn mcp playwright httpx pydantic
    echo [INFO] Installing Playwright Chromium browser...
    playwright install chromium
) else (
    call .venv\Scripts\activate.bat
)

if not exist "dashboard\dist" (
    echo [INFO] Building React + TypeScript Dashboard...
    cd dashboard
    call npm install --no-audit
    call npm run build
    cd ..
)

echo [INFO] Launching OpenAgent Browser Suite Dashboard...
echo [INFO] Opening http://localhost:8000 in your browser...
python main.py
pause
