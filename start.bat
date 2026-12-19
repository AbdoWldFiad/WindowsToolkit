
@echo off
set "ROOT=%~dp0"

echo ==============================
echo   START WINDOWS TOOLKIT 
echo ==============================

if not exist "%ROOT%config.json" (
    echo Configuration file missing.
    pause
    exit /b 1
)

python "%ROOT%toolkit.py" start

if errorlevel 1 (
    echo Startup failed.
    pause
    exit /b 1
)

start "" pythonw "%ROOT%dashboard\dashboard.py"

exit /b 0
