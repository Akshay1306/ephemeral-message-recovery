#!/bin/bash
# Ephemeral Message Recovery Tool - Linux/Mac Launcher
# Simple shell script for Unix-like systems

echo "============================================================"
echo " Ephemeral Message Recovery Tool"
echo " WhatsApp Chat Export Analyzer"
echo "============================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 is not installed"
    echo "Please install Python 3.6 or higher"
    exit 1
fi

# If no arguments provided, show usage
if [ $# -eq 0 ]; then
    echo "Usage: ./analyze.sh <chat-file> [options]"
    echo ""
    echo "Examples:"
    echo "  ./analyze.sh chat.txt"
    echo "  ./analyze.sh chat.txt --quiet"
    echo "  ./analyze.sh chat.txt -o report.html"
    echo "  ./analyze.sh chat.txt --format json"
    echo ""
    echo "For full help: ./analyze.sh --help"
    echo ""
    exit 0
fi

# Run the tool with all arguments
python3 ephemeral_tool.py "$@"

# Check if successful
if [ $? -eq 0 ]; then
    echo ""
    echo "============================================================"
    echo " Analysis Complete!"
    echo "============================================================"
else
    echo ""
    echo "[ERROR] Analysis failed"
    exit 1
fi
