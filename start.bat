@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  python -m venv .venv
  if errorlevel 1 goto error
)
".venv\Scripts\python.exe" -c "import flask, waitress" >nul 2>&1
if errorlevel 1 (
  ".venv\Scripts\python.exe" -m pip install -r requirements.txt
  if errorlevel 1 goto error
)
echo SuyLuan: http://127.0.0.1:5000
".venv\Scripts\python.exe" app.py
goto end
:error
echo Khong the khoi dong. Hay cai Python 3.11 tro len va thu lai.
:end
pause
