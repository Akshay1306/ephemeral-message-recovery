# Quick Start Guide

Get started with the Ephemeral Message Recovery Tool in 5 minutes!

## Step 1: Export Your WhatsApp Chat

### Android
1. Open WhatsApp
2. Open the conversation you want to analyze
3. Tap the **⋮** (three dots) menu → **More** → **Export chat**
4. Choose **Without media**
5. Save the file (usually named `chat.txt`)

### iPhone
1. Open WhatsApp
2. Open the conversation
3. Tap the contact/group name at the top
4. Scroll down → **Export Chat**
5. Choose **Without Media**
6. Save the file

## Step 2: Run the Tool

### Option A: GUI Mode (Easiest! 🖱️)

**Windows:**
```cmd
gui.bat
```
Double-click `gui.bat` or run from command prompt.

**Linux/Mac:**
```bash
chmod +x gui.sh
./gui.sh
```

**Or directly:**
```bash
python gui_tool.py
```

**In the GUI:**
1. Click "Browse" to select your chat.txt file
2. Choose report format (HTML/JSON/Both)
3. Click "🔍 Analyze Chat"
4. View results and reports!

### Option B: Command Line Mode ⌨️

**Windows (Easy Way):**
```cmd
analyze.bat chat.txt
```

**Windows (Direct Python):**
```cmd
python ephemeral_tool.py chat.txt
```

**Linux/Mac:**
```bash
chmod +x analyze.sh
./analyze.sh chat.txt
```

## Step 3: View Results

The tool will:
1. ✅ Analyze your chat export
2. ✅ Display results in the console
3. ✅ Generate an HTML report in `reports/`
4. ✅ Automatically name the report with timestamp

**Open the HTML report in your browser to see:**
- 🔐 View Once messages with timestamps
- 🗑️ Deleted messages
- 📊 Statistics and breakdown
- 📁 Media type classification

## Common Commands

### Basic Analysis
```bash
python ephemeral_tool.py chat.txt
```

### Save to Specific Location
```bash
python ephemeral_tool.py chat.txt -o my_report.html
```

### Generate JSON Data
```bash
python ephemeral_tool.py chat.txt --format json
```

### Both HTML and JSON
```bash
python ephemeral_tool.py chat.txt --format both
```

### Quiet Mode (Summary Only)
```bash
python ephemeral_tool.py chat.txt --quiet
```

## Understanding the Results

### View Once Messages
Messages that appear **empty** or show `<Media omitted>` without a filename are likely **viewed View Once content**. The tool shows:
- 📅 When it was sent
- 👤 Who sent it
- ❓ Type (if detectable)

### Example Output
```
🔐 CONFIRMED VIEW ONCE MESSAGES:
[1] ❓ UNKNOWN
    Date/Time: 11/11/2025 11:48 PM
    From: Contact Name
    Content: (Empty - Viewed View Once)
    🔥 This VIEW ONCE unknown is NO LONGER ACCESSIBLE
```

This tells you:
- A View Once message was sent on 11/11/2025 at 11:48 PM
- It was from "Contact Name"
- You viewed it (so it's empty now)
- The file type couldn't be determined from the export

## What If...

### No View Once Messages Found?
Your chat might not have any View Once messages, or they weren't included in the export.

### Tool Shows "File not found"?
- Check the file path is correct
- Use quotes if the path has spaces: `"C:\Users\Me\chat.txt"`
- Make sure you exported the chat correctly

### Want More Details?
Check out [USAGE.md](USAGE.md) for comprehensive documentation.

## Tips

### 💡 For Best Results:
1. Export **without media** - the tool analyzes text
2. Keep the original filename (`chat.txt`) for clarity
3. Don't edit the export file before analysis
4. Save reports for future reference

### 🔒 Privacy:
- Your chat data stays on your computer
- No data is sent anywhere
- Reports are generated locally
- You can delete exports after analysis

## Next Steps

- **Read the full documentation**: [USAGE.md](USAGE.md)
- **Explore command options**: `python ephemeral_tool.py --help`
- **Try with different chats**: Analyze multiple conversations
- **Share feedback**: Report issues or suggest features on GitHub

---

**Need Help?**
- Check [USAGE.md](USAGE.md) for detailed documentation
- Read [README.md](README.md) for project overview
- Open an issue on GitHub for support

**Found this useful?** ⭐ Star the repository!
