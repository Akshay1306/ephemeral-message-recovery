# Ephemeral Message Recovery Tool

A professional forensic tool for analyzing WhatsApp chat exports to identify and catalog View Once messages, deleted messages, and ephemeral content metadata.

## 🎯 Key Features

- **View Once Detection**: Identifies viewed ephemeral messages in chat exports
- **Media Type Classification**: Categorizes content as image, video, audio, document, or archive
- **Deleted Message Tracking**: Catalogs deleted messages with timestamps and senders
- **Professional Reports**: Generates beautiful HTML reports and machine-readable JSON
- **Chronological Sorting**: Shows most recent messages first
- **Zero Dependencies**: Pure Python - no external libraries required!
- **Command Line Interface**: Simple, powerful CLI for automation

## 📱 What It Analyzes

| Content Type | Detection |
|-----|--------|
| **View Once Messages** | ✅ Detects viewed ephemeral content with timestamps |
| **Deleted Messages** | ✅ Identifies "This message was deleted" indicators |
| **Media Type** | ✅ Classifies: Images, Videos, Audio, Documents, Archives |
| **Omitted Media** | ✅ Finds media excluded from export |

## 🚀 Quick Start

### Installation
```bash
git clone https://github.com/Akshay1306/ephemeral-message-recovery
cd ephemeral-message-recovery
```

**No dependencies required!** Pure Python 3.6+ with tkinter (included in standard Python)

### GUI Mode (Recommended for Beginners) 🖱️
```bash
# Windows
gui.bat

# Linux/Mac
chmod +x gui.sh
./gui.sh

# Or directly
python gui_tool.py
```

**Features:**
- 📁 Easy file selection with browse button
- ⚙️ Visual options for report format
- 📊 Real-time results display
- 🌐 Auto-open reports in browser
- ❓ Built-in help system

### Command Line Mode (For Advanced Users) ⌨️
```bash
# Analyze a WhatsApp chat export
python ephemeral_tool.py chat.txt

# Generate HTML report
python ephemeral_tool.py chat.txt -o report.html

# Generate JSON report
python ephemeral_tool.py chat.txt -o report.json --format json

# Generate both reports
python ephemeral_tool.py chat.txt --format both

# Quiet mode (summary only)
python ephemeral_tool.py chat.txt --quiet
```

### Exporting WhatsApp Chats

**Android:**
1. Open WhatsApp → Select chat
2. Menu (⋮) → More → Export chat
3. Choose "Without media"
4. Save `chat.txt`

**iPhone:**
1. Open WhatsApp → Select chat
2. Tap contact name → Export Chat
3. Choose "Without Media"
4. Save file

## 📊 Example Output

```
📊 ANALYSIS RESULTS:
======================================================================
Total Messages: 532

🔐 VIEW ONCE MEDIA (Ephemeral Content): 6
⚠️  Possible View Once / Omitted Media: 67

📁 MEDIA TYPE BREAKDOWN:
  📷 Images: 0
  🎥 Videos: 0
  🎵 Audio: 4
  📄 Documents: 45
  📦 Archives: 5
  ❓ Unknown: 19
```

## 📚 Documentation

### 🚀 User Guides
- **[📑 Documentation Index](DOCUMENTATION_INDEX.md)** - Complete documentation map
- **[⚡ Quick Start](QUICKSTART.md)** - 5-minute getting started guide ⭐ START HERE
- **[🖱️ GUI Guide](GUI_GUIDE.md)** - Complete graphical interface tutorial
- **[⌨️ Usage Guide](USAGE.md)** - Complete command-line reference
- **[📱 Chat Export Guide](CHAT_EXPORT_GUIDE.md)** - How to export WhatsApp chats

### 💻 Developer Documentation
- **[🔧 Technical Documentation](TECHNICAL_DOCUMENTATION.md)** - Architecture, APIs, algorithms
- **[🚢 Deployment Guide](DEPLOYMENT_GUIDE.md)** - Installation, Docker, server setup
- **[📝 Changelog](CHANGELOG.md)** - Version history and updates

### 📂 Additional Resources
- [📊 Research Notes](docs/research_notes.md)
- [🔄 Development Progress](docs/progress_log.md)
- [📄 How to Use](HOW_TO_USE.md)

## 🔍 How It Works

```
WhatsApp Chat Export (chat.txt)
         ↓
   ┌────────────────────┐
   │   Parse Messages   │ → Extract all messages with regex
   └────────────────────┘
         ↓
   ┌────────────────────┐
   │  Detect Empty Msgs │ → Find viewed View Once content
   └────────────────────┘
         ↓
   ┌────────────────────┐
   │ Classify Media Type│ → Image/Video/Audio/Document/Archive
   └────────────────────┘
         ↓
   ┌────────────────────┐
   │ Sort by Timestamp  │ → Most recent first
   └────────────────────┘
         ↓
   ┌────────────────────┐
   │ Generate Report    │ → HTML (visual) or JSON (data)
   └────────────────────┘
```

**Key Insight**: WhatsApp chat exports preserve metadata about View Once messages even after the content expires. Empty messages with timestamps indicate viewed ephemeral content.

## 🎓 Educational Value

This project demonstrates:
- Mobile forensics techniques
- SQLite database analysis
- WAL file parsing
- File carving and recovery
- Multi-source data correlation
- Forensic report generation
- Cross-platform GUI development

## ⚖️ Legal & Ethical Use

**Legal Use Cases:**
- Law enforcement with proper warrants
- Corporate investigations with consent
- Personal device recovery
- Academic research
- Security auditing

**Prohibited:**
- Unauthorized surveillance
- Privacy violations
- Illegal access to devices

## 🛠️ Project Structure

```
ephemeral-message-recovery/
├── gui_tool.py               # ⭐ GUI application (double-click friendly!)
├── ephemeral_tool.py         # ⭐ CLI tool (command-line)
├── gui.bat / gui.sh          # GUI launchers
├── parse_export.py           # Original parser with HTML generation
├── USAGE.md                  # Comprehensive usage guide
├── README.md                 # This file
├── requirements.txt          # No dependencies! (Pure Python)
├── docs/                     # Documentation
│   ├── quick_start.md
│   ├── research_notes.md
│   ├── progress_log.md
│   └── project_proposal.md
├── real_data/                # Your actual chat exports
│   └── chat.txt
├── reports/                  # Generated reports (auto-created)
│   ├── chat_analysis_*.html
│   └── chat_analysis_*.json
└── test_data/                # Test databases and samples
```

## 📊 Current Status

**Version:** 1.0.0  
**Status:** Production Ready  
**Lines of Code:** ~1,700  
**Dependencies:** None (Pure Python 3.6+ with tkinter)

**Features:**
- ✅ WhatsApp chat export parsing
- ✅ View Once message detection
- ✅ Media type classification (6 types)
- ✅ Deleted message tracking
- ✅ HTML report generation (beautiful visualizations)
- ✅ JSON export for data analysis
- ✅ Chronological sorting (newest first)
- ✅ **Graphical User Interface (GUI)** - Easy point-and-click
- ✅ Command-line interface (CLI) - For automation
- ✅ Batch processing support
- ✅ Auto-open reports in browser
- ✅ Zero external dependencies

## 💡 What You Can Learn

This project demonstrates:
- **Text Processing**: Regex patterns, Unicode handling, multiline parsing
- **Data Analysis**: Classification, sorting, aggregation
- **Report Generation**: HTML templating, CSS styling, JSON serialization
- **CLI Design**: argparse, user-friendly interfaces, error handling
- **Forensics**: Understanding how "deleted" data persists
- **Pure Python**: No dependencies - just standard library

## 🤝 Contributing

Contributions welcome! Ideas for expansion:
- Support for other messaging apps (Signal, Telegram)
- Database decryption tools
- Statistical analysis features
- GUI interface
- Automated timeline generation
- Export format variations

## 📝 License

MIT License - See LICENSE file for details.

**Ethical Use**: This tool is for educational, forensic, and legitimate investigative purposes only. Always obtain proper authorization and comply with applicable laws.

## 👤 Author

**Akshay1306**  
GitHub: [@Akshay1306](https://github.com/Akshay1306)  
Project: [ephemeral-message-recovery](https://github.com/Akshay1306/ephemeral-message-recovery)

---

⭐ If you find this tool useful, please star the repository!

💬 Questions or issues? Open an issue on GitHub.

## 🙏 Acknowledgments

- SQLite documentation
- Mobile forensics community
- Open-source forensic tools

---

**⚠️ Disclaimer:** This tool is intended for legal forensic investigations, security research, and educational purposes only. Users are responsible for ensuring compliance with applicable laws and regulations.