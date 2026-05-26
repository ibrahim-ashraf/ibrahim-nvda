@echo off
setlocal

cd /d "%~dp0"

if not exist "Data\nvda.exe" (
    echo NVDA files were not found.
    pause
    exit
)

echo Starting Ibrahim NVDA...
echo.

cd /d "Data"

start "" nvda.exe

exit