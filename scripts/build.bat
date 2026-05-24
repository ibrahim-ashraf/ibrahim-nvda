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

set BUILD=%ROOT%\build
set BUILD_CONFIG=%BUILD%\userConfig

set RELEASES=%ROOT%\releases

REM ========================================
REM VERSION
REM ========================================

set VERSION=1.0.0

REM ========================================
REM CLEAN BUILD
REM ========================================

echo Cleaning old build...

if exist "%BUILD%" rmdir /S /Q "%BUILD%"

echo.
echo Creating build directories...

mkdir "%BUILD%"
mkdir "%BUILD_CONFIG%"

REM ========================================
REM COPY PORTABLE CORE
REM ========================================

echo.
echo Copying NVDA core...

xcopy "%SOURCE_PORTABLE%" "%BUILD%" /E /I /Y >nul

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
REM CLEAN TEMP FILES
REM ========================================

echo.
echo Cleaning logs and temp files...

del /S /Q "%BUILD%\*.log" >nul 2>&1
del /S /Q "%BUILD%\*.tmp" >nul 2>&1
del /S /Q "%BUILD%\*.bak" >nul 2>&1

REM ========================================
REM CREATE RELEASE
REM ========================================

echo.
echo Creating release directory...

if not exist "%RELEASES%" mkdir "%RELEASES%"

set RELEASE_NAME=IbrahimNVDA-%VERSION%
set RELEASE_DIR=%RELEASES%\%RELEASE_NAME%

if exist "%RELEASE_DIR%" rmdir /S /Q "%RELEASE_DIR%"

mkdir "%RELEASE_DIR%"

echo.
echo Copying build to release...

xcopy "%BUILD%" "%RELEASE_DIR%" /E /I /Y >nul

REM ========================================
REM CREATE ARCHIVE
REM ========================================

echo.
echo Creating archive...

set ZIP="%ProgramFiles%\7-Zip\7z.exe"

%ZIP% a -t7z "%RELEASES%\%RELEASE_NAME%.7z" "%RELEASE_DIR%\*" >nul

echo.
echo ========================================
echo BUILD SUCCESSFUL
echo ========================================
echo.

echo Release:
echo %RELEASE_NAME%

echo.
pause