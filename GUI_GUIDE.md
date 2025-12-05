# GUI Quick Reference

## 🖱️ Using the Graphical Interface

### Starting the GUI

**Windows:**
- Double-click `gui.bat`
- Or run: `python gui_tool.py`

**Linux/Mac:**
- Run: `./gui.sh`
- Or run: `python3 gui_tool.py`

### Main Window Sections

```
┌─────────────────────────────────────────────┐
│  📱 Ephemeral Message Recovery Tool         │
│  Analyze WhatsApp chat exports...           │
├─────────────────────────────────────────────┤
│  📁 Input File                               │
│  ┌────────────────────────┐ [Browse...]     │
│  │ C:\Users\...\chat.txt  │                 │
│  └────────────────────────┘                 │
│  💡 Select a WhatsApp chat export file      │
├─────────────────────────────────────────────┤
│  ⚙️ Options                                  │
│  Report Format:                              │
│  ○ 📄 HTML Report (Visual)                   │
│  ○ 📊 JSON Export (Data)                     │
│  ○ 🔄 Both Formats                           │
│                                              │
│  ☑ 🌐 Auto-open HTML report in browser      │
├─────────────────────────────────────────────┤
│  [🔍 Analyze]  [🗑️ Clear]  [📂 Reports]  [❓] │
├─────────────────────────────────────────────┤
│  📊 Analysis Results                         │
│  ┌────────────────────────────────────────┐ │
│  │ Results appear here after analysis...  │ │
│  │                                         │ │
│  │                                         │ │
│  └────────────────────────────────────────┘ │
├─────────────────────────────────────────────┤
│  Status: Ready                               │
└─────────────────────────────────────────────┘
```

### Step-by-Step Guide

#### 1. Select Your Chat Export
- Click **"Browse..."** button
- Navigate to your exported WhatsApp chat file
- Select the `chat.txt` file
- Click **"Open"**

#### 2. Choose Report Format
Select one option:
- **📄 HTML Report**: Beautiful visual report (recommended for viewing)
- **📊 JSON Export**: Machine-readable data (for further analysis)
- **🔄 Both Formats**: Generate both HTML and JSON

#### 3. Configure Auto-Open (Optional)
- ☑ **Checked**: Report opens automatically in browser after generation
- ☐ **Unchecked**: You'll open the report manually from reports folder

#### 4. Analyze the Chat
- Click **"🔍 Analyze Chat"** button
- Watch the status bar for progress
- Wait for analysis to complete (usually takes seconds)

#### 5. View Results
Results display shows:
- **Total Messages**: Count of all messages
- **View Once Messages**: Ephemeral content detected
- **Media Breakdown**: Types of media found
- **Deleted Messages**: Count of deleted messages
- **Top 5 View Once**: Preview of most recent View Once messages
- **Generated Reports**: Paths to created files

### Button Functions

| Button | Function |
|--------|----------|
| 🔍 Analyze Chat | Start the analysis process |
| 🗑️ Clear Results | Clear the results display |
| 📂 Open Reports Folder | Open the reports directory in file explorer |
| ❓ Help | Show help documentation |

### Understanding Results

#### View Once Messages
```
[1] ❓ UNKNOWN
    Date/Time: 11/11/2025 11:48 PM
    From: Contact Name
    Content: (Empty - Viewed View Once)
    🔥 NO LONGER ACCESSIBLE
```

**What this means:**
- A View Once message was sent at that date/time
- It was from "Contact Name"
- It has been viewed (content is gone)
- File type couldn't be determined

#### Color Coding
- **Blue**: Headers and informational text
- **Orange**: View Once messages (warnings)
- **Green**: Success messages and completed actions
- **Red**: Errors or critical information

### Common Tasks

#### Analyze Multiple Chats
1. Analyze first chat
2. Click **"Clear Results"**
3. Click **"Browse"** for next chat
4. Repeat analysis

#### Find Your Reports
- Click **"📂 Open Reports Folder"**
- Reports are named: `chat_analysis_YYYYMMDD_HHMMSS.html/json`
- Most recent report has the latest timestamp

#### Re-analyze Same Chat
1. Keep the file path
2. Change report format if desired
3. Click **"🔍 Analyze Chat"** again
4. New report with new timestamp will be created

### Troubleshooting

#### "File not found" Error
- Verify the file path is correct
- Make sure the file wasn't moved or deleted
- Try browsing for the file again

#### GUI Won't Start
- Check Python is installed: `python --version`
- Ensure tkinter is available (included in standard Python)
- Try running: `python gui_tool.py` from command line to see errors

#### Analysis Takes Long Time
- Large chat files (10,000+ messages) may take longer
- Check the status bar for progress updates
- Wait for "Analysis complete!" message

#### Reports Don't Open Automatically
- Uncheck and re-check "Auto-open" option
- Manually open reports from the reports folder
- Check your default browser is set correctly

### Keyboard Shortcuts

- **Alt+F4** (Windows) or **Cmd+Q** (Mac): Close application
- **Tab**: Navigate between fields
- **Enter**: Activate focused button
- **Esc**: Close help window (if open)

### Tips & Tricks

💡 **Quick Analysis**: Keep the GUI open and analyze multiple chats in succession

💡 **Batch Export**: Export multiple WhatsApp chats first, then analyze them one by one

💡 **Compare Reports**: Generate both HTML (for viewing) and JSON (for comparing data)

💡 **Save Reports**: Reports are automatically timestamped - never overwrites old reports

💡 **Share Results**: Send the HTML report via email - it's a self-contained file

### Getting Help

From the GUI:
1. Click **"❓ Help"** button
2. Read the built-in help text
3. Close help window when done

For more detailed help:
- Read **USAGE.md** for command-line options
- Read **QUICKSTART.md** for tutorial
- Read **README.md** for project overview

### Advanced Users

If you prefer command-line:
- Use `ephemeral_tool.py` for CLI version
- Run `analyze.bat chat.txt` for quick analysis
- See `USAGE.md` for all CLI options

The GUI is perfect for:
- ✅ Beginners and non-technical users
- ✅ One-time analyses
- ✅ Visual feedback and interaction
- ✅ Quick file selection

The CLI is better for:
- ✅ Automation and scripting
- ✅ Batch processing
- ✅ Integration with other tools
- ✅ Server environments (no GUI)

---

**Happy Analyzing!** 🎉

For issues or questions, check the project documentation or open an issue on GitHub.
