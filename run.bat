@echo off
title AI Code Tester
cd /d "%~dp0"
"venv\Scripts\python.exe" -m streamlit run main.py --server.address=127.0.0.1
pause
