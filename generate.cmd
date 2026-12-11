@echo off
setlocal
set PYTHONDONTWRITEBYTECODE=1
"%~dp0.venv\Scripts\python.exe" "%~dp0generate.py" %*
exit /b %errorlevel%
