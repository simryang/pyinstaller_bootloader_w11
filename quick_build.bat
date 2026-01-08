@echo off
REM ============================================================================
REM PyInstaller Custom Bootloader - Quick Build Script
REM ============================================================================
setlocal enabledelayedexpansion

echo ======================================================================
echo PyInstaller Custom Bootloader - Quick Build
echo ======================================================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found in PATH
    exit /b 1
)

echo [1/4] Checking dependencies...
pip show build wheel >nul 2>&1
if errorlevel 1 (
    echo Installing build dependencies...
    pip install build wheel
)

echo.
echo [2/4] Building bootloader...
cd bootloader
if not exist "waf" (
    echo [ERROR] waf not found. Please run from pyinstaller root directory.
    exit /b 1
)

python waf all
if errorlevel 1 (
    echo [ERROR] Bootloader build failed
    cd ..
    exit /b 1
)
cd ..

echo.
echo [3/4] Building wheel package...
python build_wheel_with_bootloader.py
if errorlevel 1 (
    echo [ERROR] Wheel build failed
    exit /b 1
)

echo.
echo [4/4] Build complete!
echo.
echo ======================================================================
echo Build artifacts in: dist\
dir /b dist\*.whl
echo ======================================================================
echo.

REM Ask for GitHub release
set /p UPLOAD="Upload to GitHub Release? (y/N): "
if /i "%UPLOAD%"=="y" (
    echo.
    echo GitHub Release commands:
    echo.
    for %%f in (dist\*.whl) do (
        echo gh release upload v6.7.0 "%%f" --repo simryang/pyinstaller_bootloader_w11
    )
    echo.
    echo Or create a new release:
    echo gh release create v6.7.0 --repo simryang/pyinstaller_bootloader_w11 --title "PyInstaller 6.7.0 Custom" dist\*.whl
)

echo.
pause
