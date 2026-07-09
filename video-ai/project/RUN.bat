@echo off
REM Video-AI Project - Quick Start Script
REM This script starts both backend and frontend

echo.
echo ╔═══════════════════════════════════════════════════════╗
echo ║       🎥 Video-AI - Live Analysis Dashboard          ║
echo ║                                                       ║
echo ║  This will start:                                    ║
echo ║  1. FastAPI Backend (port 8000)                     ║
echo ║  2. Streamlit Frontend (port 8501)                  ║
echo ╚═══════════════════════════════════════════════════════╝
echo.

REM Check if in correct directory
if not exist "requirements.txt" (
    echo ❌ Error: requirements.txt not found!
    echo.
    echo Make sure you're in the project directory:
    echo cd "c:\Users\srima\OneDrive\Desktop\my code\video-ai\project"
    echo.
    pause
    exit /b 1
)

echo ⏳ Installing dependencies (if needed)...
pip install -q -r requirements.txt

if %errorlevel% neq 0 (
    echo ❌ Failed to install dependencies!
    echo.
    echo Try manually:
    echo   pip install -r requirements.txt
    echo.
    pause
    exit /b 1
)

echo ✅ Dependencies ready!
echo.
echo ⏳ Starting backend...
echo.

REM Start backend in a new window
start "Video-AI Backend" cmd /k "python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload"

REM Wait for backend to start
timeout /t 3 /nobreak

echo.
echo ⏳ Starting frontend...
echo.

REM Start frontend in current window
cd frontend
streamlit run app.py

REM After streamlit closes
echo.
echo ✅ Streamlit closed. Backend is still running in the other window.
echo.
pause
