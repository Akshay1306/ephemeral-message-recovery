# Ephemeral Message Recovery Tool

A specialized forensic tool for recovering "deleted" or self-destructing messages from messaging applications like WhatsApp, Signal, Telegram, and Snapchat.

## 🎯 Key Features

- **Multi-Source Recovery**: Analyzes databases, WAL files, cache directories, and memory dumps
- **App-Specific Expertise**: Deep knowledge of each app's deletion mechanisms
- **Correlation Engine**: Combines evidence from multiple sources for higher confidence
- **Forensic Reporting**: Generates professional reports (HTML/JSON/Text)
- **Dual Interface**: Both GUI and CLI available
- **Chain of Custody**: Maintains evidence integrity with hash verification

## 📱 Supported Applications

| App | Status | Capabilities |
|-----|--------|--------------|
| **WhatsApp** | ✅ Full Support | View Once messages, database analysis, cache recovery |
| **Signal** | ⚠️ Partial | Encryption handling, disappearing messages (requires key) |
| **Telegram** | 🔄 Planned | Secret chat recovery |
| **Snapchat** | 🔄 Planned | Snap cache recovery |

## 🚀 Quick Start

### Installation
```bash
git clone https://github.com/yourusername/ephemeral-recovery
cd ephemeral-recovery
```

No external dependencies required for basic functionality!

### GUI Mode (Recommended)
```bash
python recovery_tool.py
```

### CLI Mode
```bash
# Quick scan
python recovery_tool.py --cli quick-scan --db msgstore.db

# Full analysis
python recovery_tool.py --cli analyze --db msgstore.db --app whatsapp --include-wal

# With report
python recovery_tool.py --cli analyze --db msgstore.db --app whatsapp --report output.html --format html
```

## 📚 Documentation

- [Quick Start Guide](docs/quick_start.md)
- [Research Notes](docs/research_notes.md)
- [Development Progress](docs/progress_log.md)
- [Review Presentation](docs/review_presentation.md)

## 🔍 How It Works
```
Input: Device database/backup
         ↓
   ┌────────────────┐
   │  SQLite Parser │ → Main database records
   ├────────────────┤
   │   WAL Parser   │ → Recently deleted messages
   ├────────────────┤
   │ Cache Scanner  │ → Thumbnails & temp files
   ├────────────────┤
   │ Memory Forensic│ → Live memory capture
   └────────────────┘
         ↓
   Correlation Engine → Combines all sources
         ↓
   Report Generator → Professional forensic report
```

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
├── src/
│   ├── sqlite_parser.py         # Main database parser
│   ├── wal_parser.py             # WAL file recovery
│   ├── cache_scanner.py          # Cache file analysis
│   ├── signal_analyzer.py        # Signal-specific
│   ├── crypto_utils.py           # Encryption handling
│   ├── correlation_engine.py    # Multi-source correlation
│   ├── report_generator.py      # Report generation
│   ├── cli_interface.py         # Command-line interface
│   ├── gui_interface.py         # Graphical interface
│   └── utils.py                  # Helper functions
├── docs/
│   ├── project_proposal.md
│   ├── research_notes.md
│   ├── progress_log.md
│   └── quick_start.md
├── test_data/
│   └── create_sample_db.py
├── recovery_tool.py              # Main entry point
├── demo.py                       # Basic demo
└── demo_advanced.py              # Advanced demo
```

## 📊 Current Status

**Version:** 0.1.0  
**Development Time:** 2 weeks  
**Lines of Code:** ~2,000+  
**Test Coverage:** Sample data included

**Completed:**
- ✅ WhatsApp View Once recovery
- ✅ WAL file parsing
- ✅ Cache file scanning
- ✅ Correlation engine
- ✅ Report generation
- ✅ GUI & CLI interfaces

**In Progress:**
- 🔄 Signal encryption handling
- 🔄 Memory forensics module
- 🔄 Additional app support

## 🤝 Contributing

Contributions welcome! Areas needing work:
- Additional app support (Telegram, Snapchat)
- iOS backup analysis
- Memory forensics improvements
- Test coverage expansion

## 📝 License

This project is for educational and legitimate forensic purposes only.
Use responsibly and in compliance with applicable laws.

## 👤 Author

[Your Name]  
Project started: October 2024  
Contact: [Your Email]

## 🙏 Acknowledgments

- SQLite documentation
- Mobile forensics community
- Open-source forensic tools

---

**⚠️ Disclaimer:** This tool is intended for legal forensic investigations, security research, and educational purposes only. Users are responsible for ensuring compliance with applicable laws and regulations.