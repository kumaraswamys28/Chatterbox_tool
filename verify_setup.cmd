@echo off
setlocal
set PYTHONDONTWRITEBYTECODE=1
"%~dp0.venv\Scripts\python.exe" "%~dp0verify_setup.py" %*
exit /b %errorlevel%
