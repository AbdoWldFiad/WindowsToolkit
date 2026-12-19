
@echo off
setlocal

set "ROOT=%~dp0"

echo ==============================
echo   STOP WINDOWS TOOLKIT 
echo ==============================

python "%ROOT%toolkit.py" stop

echo.
echo Shutdown signal sent.

exit /b 0
