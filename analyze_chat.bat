@echo off
REM WhatsApp Chat Export Analyzer - Batch Tool
REM Quick analysis of exported WhatsApp chats

echo ============================================================
echo     WhatsApp Chat Export Analyzer
echo     Ephemeral Message Recovery Tool
echo ============================================================
echo.

if "%~1"=="" (
    echo Usage: analyze_chat.bat ^<chat_file.txt^>
    echo.
    echo Example:
    echo   analyze_chat.bat exported_chat.txt
    echo   analyze_chat.bat "WhatsApp Chat with John.txt"
    echo.
    echo To export a chat from WhatsApp:
    echo   1. Open WhatsApp on your phone
    echo   2. Open the chat you want to analyze
    echo   3. Tap three dots ^(⋮^) -^> More -^> Export chat
    echo   4. Choose "Without media" or "Include media"
    echo   5. Send to yourself and save to this folder
    echo.
    pause
    exit /b 1
)

set CHAT_FILE=%~1

if not exist "%CHAT_FILE%" (
    echo [ERROR] File not found: %CHAT_FILE%
    echo.
    pause
    exit /b 1
)

echo [+] Analyzing: %CHAT_FILE%
echo.

python parse_export.py "%CHAT_FILE%"

echo.
echo ============================================================
echo Analysis Complete!
echo ============================================================
echo.
echo The HTML report has been saved to: real_data\reports\
echo Open it in your browser to see the full results.
echo.
pause
