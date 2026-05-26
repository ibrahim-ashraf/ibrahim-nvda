@echo off
setlocal enabledelayedexpansion

echo ========================================
echo Ibrahim NVDA DEV SYNC
echo ========================================
echo.

REM ROOT
set ROOT=%~dp0..

REM DEV
set DEV=%ROOT%\dev
set DEV_CONFIG=%DEV%\Data\userConfig

REM TARGETS
set SOURCE_CONFIG=%ROOT%\source\config
set SOURCE_ADDONS=%ROOT%\source\addons

set LOCAL_ADDONS=%ROOT%\local-assets\addons

REM CLEAN OLD CONFIG
echo Cleaning source config...

if exist "%SOURCE_CONFIG%" rmdir /S /Q "%SOURCE_CONFIG%"

mkdir "%SOURCE_CONFIG%"

REM COPY CONFIG
echo.
echo Copying config...

xcopy "%DEV_CONFIG%" "%SOURCE_CONFIG%" /E /I /Y >nul

REM REMOVE ADDONS FROM CONFIG
if exist "%SOURCE_CONFIG%\addons" (
    rmdir /S /Q "%SOURCE_CONFIG%\addons"
)

REM CLEAN SOURCE ADDONS
echo.
echo Cleaning source addons...

if exist "%SOURCE_ADDONS%" rmdir /S /Q "%SOURCE_ADDONS%"

mkdir "%SOURCE_ADDONS%"

REM CLEAN LOCAL ADDONS
if exist "%LOCAL_ADDONS%" rmdir /S /Q "%LOCAL_ADDONS%"

mkdir "%LOCAL_ADDONS%"

REM SPLIT ADDONS
REM COPY ROOT ADDON FILES

echo.
echo Copying addon root files...

copy "%DEV_CONFIG%\addons\*.json" "%SOURCE_ADDONS%\" >nul 2>&1
copy "%DEV_CONFIG%\addons\*.ini" "%SOURCE_ADDONS%\" >nul 2>&1
copy "%DEV_CONFIG%\addons\*.txt" "%SOURCE_ADDONS%\" >nul 2>&1

echo.
echo Splitting addons...

for /D %%A in ("%DEV_CONFIG%\addons\*") do (

    set NAME=%%~nxA

    if /I "!NAME!"=="acapela Infovox3" (

        echo Local addon: !NAME!

        xcopy "%%A" "%LOCAL_ADDONS%\!NAME!" /E /I /Y >nul

    ) else (

        echo Source addon: !NAME!

        xcopy "%%A" "%SOURCE_ADDONS%\!NAME!" /E /I /Y >nul
    )
)

echo.
echo DEV SYNC COMPLETED
echo.

pause