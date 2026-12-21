@echo off
title AI Code Tester
cd /d "%~dp0"

set "VENV=venv"

if exist ".venv\Scripts\python.exe" set "VENV=.venv"

if not exist "%VENV%\Scripts\python.exe" (
    python -m venv "%VENV%"
    if errorlevel 1 goto error
)

"%VENV%\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto error

"%VENV%\Scripts\python.exe" -m streamlit run main.py --server.address=127.0.0.1
if errorlevel 1 goto error

exit /b 0

:error
pause
exit /b 1
