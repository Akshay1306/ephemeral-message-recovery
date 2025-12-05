@echo off
REM Ephemeral Message Recovery Tool - Windows Launcher
REM Simple batch script for Windows users

echo ============================================================
echo  Ephemeral Message Recovery Tool
echo  WhatsApp Chat Export Analyzer
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.6 or higher from python.org
    pause
    exit /b 1
)

REM If no arguments provided, show usage
if "%~1"=="" (
    echo Usage: analyze.bat ^<chat-file^> [options]
    echo.
    echo Examples:
    echo   analyze.bat chat.txt
    echo   analyze.bat chat.txt --quiet
    echo   analyze.bat chat.txt -o report.html
    echo   analyze.bat chat.txt --format json
    echo.
    echo For full help: analyze.bat --help
    echo.
    pause
    exit /b 0
)

REM Run the tool with all arguments
python ephemeral_tool.py %*

REM Check if successful
if errorlevel 1 (
    echo.
    echo [ERROR] Analysis failed
    pause
    exit /b 1
)

echo.
echo ============================================================
echo  Analysis Complete!
echo ============================================================
pause
