@echo off
REM Ephemeral Message Recovery Tool - GUI Launcher
REM Launch the graphical user interface

echo ============================================================
echo  Ephemeral Message Recovery Tool - GUI Mode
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

REM Launch GUI
echo Starting GUI...
python gui_tool.py

if errorlevel 1 (
    echo.
    echo [ERROR] Failed to start GUI
    pause
    exit /b 1
)
