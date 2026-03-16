@echo off
cd /d "%~dp0"
start /b python app.py
timeout /t 2 /nobreak >nul             REM Wait 2 seconds for the server to start
start "" http://127.0.0.1:5000
exit