@echo off
setlocal

set SCRIPT_DIR=%~dp0
set ROOT=%SCRIPT_DIR%..

set TARGET=%ROOT%\Run Ibrahim NVDA.bat
set SHORTCUT=%USERPROFILE%\Desktop\Ibrahim NVDA.lnk

powershell -Command ^
"$s=(New-Object -COM WScript.Shell).CreateShortcut('%SHORTCUT%');$s.TargetPath='%TARGET%';$s.WorkingDirectory='%ROOT%';$s.Save()"

echo.
echo Desktop shortcut created successfully.
echo.

pause