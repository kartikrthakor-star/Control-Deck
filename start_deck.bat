@echo off
cd /d "%~dp0"

call "%~dp0.venv\Scripts\activate.bat"

python -m uvicorn main:app --host 0.0.0.0 --port 8000 >> "%~dp0deck.log" 2>&1