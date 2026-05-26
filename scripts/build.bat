@echo off
setlocal enabledelayedexpansion

echo ========================================
echo Ibrahim NVDA Build System
echo ========================================
echo.

REM ========================================
REM ROOT
REM ========================================

set ROOT=%~dp0..

REM ========================================
REM PATHS
REM ========================================

set SOURCE_PORTABLE=%ROOT%\source\portable
set SOURCE_CONFIG=%ROOT%\source\config
set SOURCE_ADDONS=%ROOT%\source\addons

set LOCAL_ASSETS=%ROOT%\local-assets

set BUILD=%ROOT%\build

set BUILD_DATA=%BUILD%\Data
set BUILD_CONFIG=%BUILD_DATA%\userConfig

set RELEASES=%ROOT%\releases

REM ========================================
REM VERSION
REM ========================================

for /f "tokens=2 delims=:," %%A in (
  'findstr /i "\"version\"" "%ROOT%\version.json"'
) do (
  set VERSION=%%~A
)

set VERSION=%VERSION:"=%
set VERSION=%VERSION: =%

echo Version: %VERSION%
echo.

REM ========================================
REM CLEAN BUILD
REM ========================================

echo Cleaning old build...

if exist "%BUILD%" rmdir /S /Q "%BUILD%"

echo.
echo Creating build directories...

mkdir "%BUILD%"
mkdir "%BUILD_DATA%"
mkdir "%BUILD_CONFIG%"

REM ========================================
REM COPY NVDA CORE
REM ========================================

echo.
echo Copying NVDA core...

xcopy "%SOURCE_PORTABLE%" "%BUILD_DATA%" /E /I /Y >nul

REM ========================================
REM COPY LAUNCHER FILES
REM ========================================

echo.
echo Copying launcher files...

xcopy "%ROOT%\source\launcher" "%BUILD%" /E /I /Y >nul

REM ========================================
REM COPY CONFIG
REM ========================================

echo.
echo Copying config...

xcopy "%SOURCE_CONFIG%" "%BUILD_CONFIG%" /E /I /Y >nul

REM ========================================
REM COPY ADDONS
REM ========================================

echo.
echo Copying addons...

mkdir "%BUILD_CONFIG%\addons"

xcopy "%SOURCE_ADDONS%" "%BUILD_CONFIG%\addons" /E /I /Y >nul

REM ========================================
REM COPY LOCAL ASSETS
REM ========================================

if exist "%LOCAL_ASSETS%\addons" (

    echo.
    echo Copying local addons...

    xcopy "%LOCAL_ASSETS%\addons" "%BUILD_CONFIG%\addons" /E /I /Y >nul
)

REM ========================================
REM CLEAN TEMP FILES
REM ========================================

echo.
echo Cleaning temp files...

del /S /Q "%BUILD_DATA%\*.log" >nul 2>&1
del /S /Q "%BUILD_DATA%\*.tmp" >nul 2>&1
del /S /Q "%BUILD_DATA%\*.bak" >nul 2>&1
del /S /Q "%BUILD_DATA%\*.pickle" >nul 2>&1

REM ========================================
REM RELEASE
REM ========================================

if not exist "%RELEASES%" mkdir "%RELEASES%"

set RELEASE_NAME=IbrahimNVDA-%VERSION%
set RELEASE_DIR=%RELEASES%\%RELEASE_NAME%

echo.
echo Creating release...

if exist "%RELEASE_DIR%" rmdir /S /Q "%RELEASE_DIR%"

mkdir "%RELEASE_DIR%"

xcopy "%BUILD%" "%RELEASE_DIR%" /E /I /Y >nul

REM ========================================
REM CREATE ZIP ARCHIVE
REM ========================================

echo.
echo Creating archive...

set ZIP="%ProgramFiles%\7-Zip\7z.exe"

set ARCHIVE=%RELEASES%\%RELEASE_NAME%.zip

if exist "%ARCHIVE%" del "%ARCHIVE%"

%ZIP% a -tzip "%ARCHIVE%" "%RELEASE_DIR%\*" >nul

REM ========================================
REM BUILD INFO
REM ========================================

echo.
echo ========================================
echo BUILD SUCCESSFUL
echo ========================================
echo.

echo Version: %VERSION%
echo Release: %RELEASE_NAME%

echo.
pause