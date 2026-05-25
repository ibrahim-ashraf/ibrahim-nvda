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

set LOCAL_ADDONS=%ROOT%\local-assets\addons

set DEV=%ROOT%\dev
set DEV_CONFIG=%DEV%\userConfig

REM CLEAN DEV
echo Cleaning dev directory...

mkdir "%DEV%"
mkdir "%DEV_CONFIG%"

REM COPY PORTABLE
echo.
echo Copying portable core...

xcopy "%SOURCE_PORTABLE%" "%DEV%" /E /I /Y >nul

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

start "" "%DEV%\nvda.exe"

echo.
echo DEV BUILD READY
echo.

pause