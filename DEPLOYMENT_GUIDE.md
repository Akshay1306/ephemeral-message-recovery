# Deployment Guide

## Ephemeral Message Recovery Tool - Deployment & Distribution

### Table of Contents
1. [Prerequisites](#prerequisites)
2. [Installation Methods](#installation-methods)
3. [Platform-Specific Setup](#platform-specific-setup)
4. [Creating Executables](#creating-executables)
5. [Docker Deployment](#docker-deployment)
6. [Server Deployment](#server-deployment)
7. [Troubleshooting](#troubleshooting)

---

## Prerequisites

### System Requirements

**Minimum:**
- Python 3.6 or higher
- 50 MB disk space
- 256 MB RAM
- Any modern operating system (Windows 7+, macOS 10.12+, Linux kernel 3.10+)

**Recommended:**
- Python 3.9 or higher
- 100 MB disk space
- 512 MB RAM
- 64-bit operating system

### Software Dependencies

**Required:**
- Python 3.6+ with tkinter (GUI mode only)
- Standard Python library (no external packages!)

**Optional:**
- Git (for cloning repository)
- Web browser (for viewing HTML reports)
- Text editor (for viewing source code)

### Verifying Installation

```powershell
# Check Python version
python --version
# Should output: Python 3.6.0 or higher

# Check tkinter (GUI support)
python -c "import tkinter; print('tkinter OK')"
# Should output: tkinter OK

# Verify tool installation
python ephemeral_tool.py --version
# Should output: ephemeral_tool.py 1.0.0
```

---

## Installation Methods

### Method 1: Git Clone (Recommended for Developers)

```bash
# Clone the repository
git clone https://github.com/Akshay1306/ephemeral-message-recovery.git

# Navigate to directory
cd ephemeral-message-recovery

# Verify installation
python ephemeral_tool.py --help
```

**Advantages:**
- Easy updates with `git pull`
- Full repository history
- Contribution-ready setup

### Method 2: Direct Download

1. Visit: https://github.com/Akshay1306/ephemeral-message-recovery
2. Click "Code" → "Download ZIP"
3. Extract to desired location
4. Open command prompt/terminal in extracted folder
5. Run: `python ephemeral_tool.py --help`

**Advantages:**
- No Git required
- Simple for end users
- Smaller download size

### Method 3: Standalone Script

Download only the essential files:

```bash
# Download core files
curl -O https://raw.githubusercontent.com/Akshay1306/ephemeral-message-recovery/master/ephemeral_tool.py
curl -O https://raw.githubusercontent.com/Akshay1306/ephemeral-message-recovery/master/parse_export.py

# Run directly
python ephemeral_tool.py chat.txt
```

**Advantages:**
- Minimal download
- Self-contained
- Easy to distribute

---

## Platform-Specific Setup

### Windows

#### Setup via Command Prompt

```cmd
# 1. Download repository
git clone https://github.com/Akshay1306/ephemeral-message-recovery.git
cd ephemeral-message-recovery

# 2. Create desktop shortcuts (optional)
copy gui.bat "%USERPROFILE%\Desktop\WhatsApp Analyzer.bat"

# 3. Add to PATH (optional)
setx PATH "%PATH%;%CD%"

# 4. Test installation
python ephemeral_tool.py --version
```

#### Creating Windows Shortcuts

**GUI Shortcut:**
1. Right-click desktop → New → Shortcut
2. Location: `C:\Python39\pythonw.exe "D:\path\to\gui_tool.py"`
3. Name: "WhatsApp Analyzer"
4. Click Finish
5. Right-click shortcut → Properties → Change Icon

**CLI Shortcut:**
```cmd
# Create .bat file
@echo off
cd /d "D:\path\to\ephemeral-message-recovery"
cmd /k python ephemeral_tool.py
```

#### Windows Registry Integration (Advanced)

Add context menu entry to analyze files by right-clicking:

```reg
Windows Registry Editor Version 5.00

[HKEY_CLASSES_ROOT\*\shell\Analyze with WhatsApp Tool]
@="Analyze WhatsApp Chat"

[HKEY_CLASSES_ROOT\*\shell\Analyze with WhatsApp Tool\command]
@="\"C:\\Python39\\python.exe\" \"D:\\path\\to\\ephemeral_tool.py\" \"%1\""
```

Save as `register_context_menu.reg` and double-click to install.

### macOS

#### Setup via Terminal

```bash
# 1. Install Python 3 (if not already installed)
brew install python3

# 2. Clone repository
git clone https://github.com/Akshay1306/ephemeral-message-recovery.git
cd ephemeral-message-recovery

# 3. Make scripts executable
chmod +x gui.sh analyze.sh

# 4. Create alias (optional)
echo 'alias whatsapp-analyze="python3 ~/ephemeral-message-recovery/ephemeral_tool.py"' >> ~/.zshrc
source ~/.zshrc

# 5. Test installation
python3 ephemeral_tool.py --version
```

#### Creating macOS Application Bundle

Create `WhatsApp Analyzer.app`:

```bash
#!/bin/bash
# create_mac_app.sh

APP_NAME="WhatsApp Analyzer"
SCRIPT_PATH="$PWD/gui_tool.py"

mkdir -p "$APP_NAME.app/Contents/MacOS"
mkdir -p "$APP_NAME.app/Contents/Resources"

# Create launcher script
cat > "$APP_NAME.app/Contents/MacOS/launcher.sh" <<EOF
#!/bin/bash
cd "\$(dirname "\$0")/../../../"
python3 gui_tool.py
EOF

chmod +x "$APP_NAME.app/Contents/MacOS/launcher.sh"

# Create Info.plist
cat > "$APP_NAME.app/Contents/Info.plist" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>CFBundleExecutable</key>
    <string>launcher.sh</string>
    <key>CFBundleName</key>
    <string>$APP_NAME</string>
</dict>
</plist>
EOF

echo "Created $APP_NAME.app"
```

Run: `bash create_mac_app.sh`

### Linux

#### Setup via Terminal

```bash
# 1. Ensure Python 3 and tkinter are installed
sudo apt-get update
sudo apt-get install python3 python3-tk  # Debian/Ubuntu
# OR
sudo dnf install python3 python3-tkinter  # Fedora
# OR
sudo pacman -S python tk                   # Arch

# 2. Clone repository
git clone https://github.com/Akshay1306/ephemeral-message-recovery.git
cd ephemeral-message-recovery

# 3. Make scripts executable
chmod +x gui.sh analyze.sh

# 4. Install to /usr/local/bin (optional)
sudo ln -s "$PWD/ephemeral_tool.py" /usr/local/bin/whatsapp-analyze
sudo chmod +x /usr/local/bin/whatsapp-analyze

# 5. Test installation
python3 ephemeral_tool.py --version
```

#### Creating Desktop Entry

Create `~/.local/share/applications/whatsapp-analyzer.desktop`:

```ini
[Desktop Entry]
Type=Application
Name=WhatsApp Analyzer
Comment=Analyze WhatsApp chat exports
Exec=python3 /path/to/gui_tool.py
Icon=/path/to/icon.png
Terminal=false
Categories=Utility;Forensics;
```

Make executable and update desktop database:
```bash
chmod +x ~/.local/share/applications/whatsapp-analyzer.desktop
update-desktop-database ~/.local/share/applications/
```

---

## Creating Executables

### Using PyInstaller

**Installation:**
```bash
pip install pyinstaller
```

#### Windows Executable (.exe)

```bash
# GUI executable
pyinstaller --onefile --windowed --name "WhatsApp Analyzer" gui_tool.py

# CLI executable
pyinstaller --onefile --name "ephemeral_tool" ephemeral_tool.py

# Output in dist/ folder
```

**Advanced Options:**
```bash
pyinstaller --onefile \
    --windowed \
    --name "WhatsApp Analyzer" \
    --icon=icon.ico \
    --add-data "README.md;." \
    gui_tool.py
```

#### macOS Application (.app)

```bash
pyinstaller --onefile \
    --windowed \
    --name "WhatsApp Analyzer" \
    --icon=icon.icns \
    gui_tool.py

# Output: dist/WhatsApp Analyzer.app
```

#### Linux Binary

```bash
pyinstaller --onefile \
    --name "whatsapp-analyzer" \
    gui_tool.py

# Output: dist/whatsapp-analyzer
chmod +x dist/whatsapp-analyzer
```

### Using cx_Freeze

**Installation:**
```bash
pip install cx_Freeze
```

**Create `setup.py`:**
```python
from cx_Freeze import setup, Executable

build_exe_options = {
    "packages": ["tkinter", "re", "json", "datetime"],
    "include_files": ["README.md", "LICENSE"]
}

setup(
    name="WhatsApp Analyzer",
    version="1.0.0",
    description="Analyze WhatsApp chat exports",
    options={"build_exe": build_exe_options},
    executables=[
        Executable("gui_tool.py", base="Win32GUI", target_name="WhatsApp Analyzer"),
        Executable("ephemeral_tool.py", base=None, target_name="ephemeral_tool")
    ]
)
```

**Build:**
```bash
python setup.py build
```

### Distribution Package

**Create distributable ZIP:**
```bash
# Windows
powershell Compress-Archive -Path ephemeral-message-recovery -DestinationPath whatsapp-analyzer-v1.0.0-windows.zip

# Linux/macOS
tar -czf whatsapp-analyzer-v1.0.0-linux.tar.gz ephemeral-message-recovery/
```

---

## Docker Deployment

### Dockerfile

```dockerfile
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy application files
COPY ephemeral_tool.py parse_export.py ./
COPY docs/ ./docs/

# Create output directory
RUN mkdir -p /app/reports

# Set entrypoint
ENTRYPOINT ["python", "ephemeral_tool.py"]

# Default command (show help)
CMD ["--help"]
```

### Building Docker Image

```bash
# Build image
docker build -t whatsapp-analyzer:1.0.0 .

# Tag for distribution
docker tag whatsapp-analyzer:1.0.0 akshay1306/whatsapp-analyzer:latest

# Push to Docker Hub (optional)
docker push akshay1306/whatsapp-analyzer:latest
```

### Running Docker Container

```bash
# Analyze a chat file
docker run -v "$(pwd):/data" whatsapp-analyzer:1.0.0 /data/chat.txt

# Generate HTML report
docker run -v "$(pwd):/data" whatsapp-analyzer:1.0.0 /data/chat.txt -o /data/report.html

# Interactive mode
docker run -it -v "$(pwd):/data" whatsapp-analyzer:1.0.0 bash
```

### Docker Compose

**`docker-compose.yml`:**
```yaml
version: '3.8'

services:
  analyzer:
    build: .
    volumes:
      - ./data:/data
      - ./reports:/app/reports
    command: /data/chat.txt -o /app/reports/analysis.html
```

**Usage:**
```bash
docker-compose up
```

---

## Server Deployment

### Web API Wrapper

Create `api_server.py`:

```python
from flask import Flask, request, send_file
import os
from ephemeral_tool import parse_whatsapp_export, generate_html_report

app = Flask(__name__)

@app.route('/analyze', methods=['POST'])
def analyze():
    if 'file' not in request.files:
        return {'error': 'No file provided'}, 400
    
    file = request.files['file']
    
    # Save uploaded file
    upload_path = f'/tmp/{file.filename}'
    file.save(upload_path)
    
    # Analyze
    results = parse_whatsapp_export(upload_path)
    
    # Generate report
    report_path = f'/tmp/report_{os.getpid()}.html'
    generate_html_report(results, report_path)
    
    # Return report
    return send_file(report_path, as_attachment=True)

@app.route('/health', methods=['GET'])
def health():
    return {'status': 'healthy', 'version': '1.0.0'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

### Nginx Configuration

**`/etc/nginx/sites-available/whatsapp-analyzer`:**
```nginx
server {
    listen 80;
    server_name analyzer.example.com;
    
    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        client_max_body_size 50M;
    }
}
```

### Systemd Service

**`/etc/systemd/system/whatsapp-analyzer.service`:**
```ini
[Unit]
Description=WhatsApp Analyzer API
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/opt/whatsapp-analyzer
ExecStart=/usr/bin/python3 /opt/whatsapp-analyzer/api_server.py
Restart=always

[Install]
WantedBy=multi-user.target
```

**Enable and start:**
```bash
sudo systemctl enable whatsapp-analyzer
sudo systemctl start whatsapp-analyzer
sudo systemctl status whatsapp-analyzer
```

---

## Troubleshooting

### Common Issues

#### "Python not found"

**Windows:**
```cmd
# Install Python from python.org
# Add to PATH during installation
# Or manually add: C:\Python39\
```

**Linux:**
```bash
sudo apt-get install python3
# OR
sudo yum install python3
```

#### "No module named 'tkinter'"

**Ubuntu/Debian:**
```bash
sudo apt-get install python3-tk
```

**Fedora:**
```bash
sudo dnf install python3-tkinter
```

**macOS:**
```bash
brew install python-tk
```

**Windows:**
Reinstall Python with "tcl/tk" option checked.

#### "Permission denied"

**Linux/macOS:**
```bash
chmod +x gui.sh analyze.sh
chmod +x ephemeral_tool.py gui_tool.py
```

**Windows:**
Run Command Prompt as Administrator.

#### "File encoding error"

```bash
# Convert file to UTF-8
iconv -f ISO-8859-1 -t UTF-8 chat.txt > chat_utf8.txt

# Or in Python
with open('chat.txt', 'r', encoding='latin-1') as f:
    content = f.read()
with open('chat_utf8.txt', 'w', encoding='utf-8') as f:
    f.write(content)
```

#### "Module import error"

Ensure all files are in same directory:
```bash
ls -l
# Should show:
# ephemeral_tool.py
# parse_export.py
# gui_tool.py
```

### Performance Issues

#### Slow Analysis

**Solution 1: Use quiet mode**
```bash
python ephemeral_tool.py chat.txt --quiet
```

**Solution 2: Disable HTML generation**
```bash
python ephemeral_tool.py chat.txt --format json
```

**Solution 3: Split large files**
```bash
# Split by date range
grep "^11/11/2025" chat.txt > chat_nov11.txt
python ephemeral_tool.py chat_nov11.txt
```

#### High Memory Usage

**Solution: Process in streaming mode**
```python
# Modified parser for large files
def parse_streaming(filepath):
    with open(filepath) as f:
        for line in f:
            if msg := parse_line(line):
                yield msg
                # Process immediately, don't store
```

### GUI Issues

#### Window doesn't appear

**Check display:**
```bash
echo $DISPLAY  # Linux
# Should output: :0 or similar
```

**Run in terminal mode:**
```bash
python gui_tool.py 2>&1 | tee gui_errors.log
```

#### Buttons not responding

**Solution:**
```python
# Ensure tkinter event loop is running
root = tk.Tk()
app = EphemeralRecoveryGUI(root)
root.mainloop()  # Must be called
```

---

## Security Considerations

### File Permissions

```bash
# Restrict access to reports
chmod 600 reports/*.html

# Make scripts read-only
chmod 444 *.py

# Executable only for owner
chmod 700 gui.sh analyze.sh
```

### Secure Deployment

1. **Never run as root/administrator**
2. **Validate all input files**
3. **Sanitize output paths**
4. **Use HTTPS for web deployment**
5. **Implement rate limiting**
6. **Log access attempts**

### Data Protection

```python
# Encrypt reports
from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher = Fernet(key)

with open('report.html', 'rb') as f:
    encrypted = cipher.encrypt(f.read())

with open('report.html.enc', 'wb') as f:
    f.write(encrypted)
```

---

## Automated Deployment

### GitHub Actions Workflow

**`.github/workflows/release.yml`:**
```yaml
name: Build and Release

on:
  push:
    tags:
      - 'v*'

jobs:
  build-windows:
    runs-on: windows-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      - name: Install PyInstaller
        run: pip install pyinstaller
      - name: Build executable
        run: pyinstaller --onefile gui_tool.py
      - name: Upload artifact
        uses: actions/upload-artifact@v2
        with:
          name: windows-exe
          path: dist/gui_tool.exe

  build-linux:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
      - name: Build
        run: pyinstaller --onefile gui_tool.py
      - name: Upload
        uses: actions/upload-artifact@v2
        with:
          name: linux-binary
          path: dist/gui_tool
```

### Ansible Playbook

**`deploy.yml`:**
```yaml
---
- hosts: servers
  tasks:
    - name: Install Python
      apt:
        name: python3
        state: present
    
    - name: Clone repository
      git:
        repo: 'https://github.com/Akshay1306/ephemeral-message-recovery.git'
        dest: /opt/whatsapp-analyzer
    
    - name: Set permissions
      file:
        path: /opt/whatsapp-analyzer
        owner: www-data
        group: www-data
        mode: '0755'
        recurse: yes
```

**Run:**
```bash
ansible-playbook -i hosts deploy.yml
```

---

## Update Procedures

### Manual Update

```bash
cd ephemeral-message-recovery
git pull origin master
python ephemeral_tool.py --version  # Verify
```

### Automated Update Script

**`update.sh`:**
```bash
#!/bin/bash

echo "Updating WhatsApp Analyzer..."

cd "$(dirname "$0")"
git fetch origin
LOCAL=$(git rev-parse HEAD)
REMOTE=$(git rev-parse origin/master)

if [ "$LOCAL" != "$REMOTE" ]; then
    echo "Update available, pulling changes..."
    git pull origin master
    echo "Update complete!"
else
    echo "Already up to date."
fi
```

### Version Checking

```python
import urllib.request
import json

def check_for_updates():
    url = "https://api.github.com/repos/Akshay1306/ephemeral-message-recovery/releases/latest"
    response = urllib.request.urlopen(url)
    data = json.loads(response.read())
    
    latest_version = data['tag_name']
    current_version = "v1.0.0"
    
    if latest_version != current_version:
        print(f"Update available: {latest_version}")
        print(f"Download: {data['html_url']}")
```

---

## Backup & Restore

### Backup Configuration

```bash
# Backup tool and data
tar -czf whatsapp-analyzer-backup-$(date +%Y%m%d).tar.gz \
    ephemeral-message-recovery/ \
    reports/

# Backup to cloud (AWS S3)
aws s3 cp whatsapp-analyzer-backup-*.tar.gz s3://my-backups/
```

### Restore from Backup

```bash
# Extract backup
tar -xzf whatsapp-analyzer-backup-20251113.tar.gz

# Verify integrity
python ephemeral_tool.py --version
python gui_tool.py  # Test GUI
```

---

## Support & Maintenance

### Log Rotation

```bash
# /etc/logrotate.d/whatsapp-analyzer
/var/log/whatsapp-analyzer/*.log {
    daily
    rotate 7
    compress
    delaycompress
    missingok
    notifempty
}
```

### Health Monitoring

```bash
# monitor.sh
#!/bin/bash

if ! python3 -c "import ephemeral_tool" 2>/dev/null; then
    echo "ERROR: Tool import failed" | mail -s "Alert" admin@example.com
fi

if ! pgrep -f "gui_tool.py" > /dev/null; then
    echo "WARNING: GUI not running"
fi
```

### Crash Reporting

```python
import sys
import traceback

def exception_handler(exc_type, exc_value, exc_traceback):
    with open('crash_report.log', 'a') as f:
        f.write(f"\n{'='*50}\n")
        f.write(f"Timestamp: {datetime.now()}\n")
        traceback.print_exception(exc_type, exc_value, exc_traceback, file=f)

sys.excepthook = exception_handler
```

---

*Last Updated: November 14, 2025*
