@echo off
setlocal

echo ========================================
echo Ibrahim NVDA DEV BUILD
echo ========================================
echo.

REM ROOT
set ROOT=%~dp0..

REM PATHS
set SOURCE_PORTABLE=%ROOT%\source\portable
set SOURCE_CONFIG=%ROOT%\source\config
set SOURCE_ADDONS=%ROOT%\source\addons

set SOURCE_LAUNCHER=%ROOT%\source\launcher

set LOCAL_ADDONS=%ROOT%\local-assets\addons

set DEV=%ROOT%\dev
set DEV_DATA=%DEV%\Data
set DEV_CONFIG=%DEV_DATA%\userConfig

REM CLEAN DEV
echo Cleaning dev directory...

if exist "%DEV%" rmdir /S /Q "%DEV%"

mkdir "%DEV%"
mkdir "%DEV_DATA%"
mkdir "%DEV_CONFIG%"

REM COPY PORTABLE
echo.
echo Copying portable core...

xcopy "%SOURCE_PORTABLE%" "%DEV_DATA%" /E /I /Y >nul

REM COPY LAUNCHER
echo.
echo Copying launcher files...

xcopy "%SOURCE_LAUNCHER%" "%DEV%" /E /I /Y >nul

REM COPY CONFIG
echo.
echo Copying config...

xcopy "%SOURCE_CONFIG%" "%DEV_CONFIG%" /E /I /Y >nul

REM COPY ADDONS
echo.
echo Copying addons...

mkdir "%DEV_CONFIG%\addons"

xcopy "%SOURCE_ADDONS%" "%DEV_CONFIG%\addons" /E /I /Y >nul

REM COPY LOCAL ADDONS
if exist "%LOCAL_ADDONS%" (

    echo.
    echo Copying local addons...

    xcopy "%LOCAL_ADDONS%" "%DEV_CONFIG%\addons" /E /I /Y >nul
)

REM RUN NVDA
echo.
echo Starting NVDA...

start "" "%DEV%\Run Ibrahim NVDA.bat"

echo.
echo DEV BUILD READY
echo.

pause