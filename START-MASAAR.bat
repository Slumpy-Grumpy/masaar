@echo off
title MASAAR
cd /d "%~dp0"
echo ============================================
echo   MASAAR - Check before you act
echo ============================================

where py >nul 2>nul
if errorlevel 1 (
  echo.
  echo Python is not installed.
  echo Install Python 3.11+ from https://www.python.org/downloads/
  echo and tick "Add Python to PATH", then double-click this file again.
  pause
  exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
  echo.
  echo [1/3] First-time setup: creating a private Python environment...
  py -m venv .venv
  if errorlevel 1 ( echo Could not create the environment. & pause & exit /b 1 )
)

echo [2/3] Installing / checking packages (first time takes a minute)...
".venv\Scripts\python.exe" -m pip install -q --disable-pip-version-check -r requirements-dev.txt
if errorlevel 1 ( echo Package install failed. Check your internet and try again. & pause & exit /b 1 )

if not exist ".env" copy ".env.example" ".env" >nul

findstr /R /C:"^OPENAI_API_KEY=..*" ".env" >nul
if errorlevel 1 (
  echo.
  echo --------------------------------------------
  echo  No OpenAI API key yet.
  echo  Notepad will open the .env file now.
  echo  Paste your key right after OPENAI_API_KEY=
  echo  then press Ctrl+S to save and close Notepad.
  echo  (Leave it empty to use demo mode.)
  echo --------------------------------------------
  notepad ".env"
)

echo.
echo [3/3] Starting MASAAR at http://127.0.0.1:8000
echo Keep this window open. Close it (or press Ctrl+C) to stop MASAAR.
start "" "http://127.0.0.1:8000"
".venv\Scripts\python.exe" -m uvicorn backend.main:app --port 8000
pause
