#!/bin/bash
# Ephemeral Message Recovery Tool - GUI Launcher (Linux/Mac)

echo "============================================================"
echo " Ephemeral Message Recovery Tool - GUI Mode"
echo "============================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 is not installed"
    echo "Please install Python 3.6 or higher"
    exit 1
fi

# Launch GUI
echo "Starting GUI..."
python3 gui_tool.py

if [ $? -ne 0 ]; then
    echo ""
    echo "[ERROR] Failed to start GUI"
    exit 1
fi
