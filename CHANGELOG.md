# Changelog

All notable changes to the Ephemeral Message Recovery Tool.

## [1.0.0] - 2025-11-13

### 🎉 Initial Release

Complete, production-ready tool for analyzing WhatsApp chat exports with both GUI and CLI interfaces.

### ✨ Features Added

#### User Interfaces
- **Graphical User Interface (GUI)**: Modern tkinter-based GUI with:
  - File browser for easy selection
  - Radio buttons for report format selection
  - Real-time analysis progress
  - Color-coded results display
  - Auto-open reports in browser
  - Built-in help system
  - Cross-platform compatibility
- **Command-Line Interface (CLI)**: Full argparse-based CLI for automation

#### Core Functionality
- **WhatsApp Chat Export Parser**: Full support for WhatsApp text export format
- **View Once Detection**: Identifies viewed ephemeral messages (empty messages)
- **Media Type Classification**: 6 categories (Image, Video, Audio, Document, Archive, Unknown)
- **Deleted Message Tracking**: Catalogs "This message was deleted" indicators
- **Unicode Handling**: Proper support for special characters and narrow spaces (U+202F)
- **Multiline Message Parsing**: Correctly handles messages spanning multiple lines

#### Reporting
- **HTML Report Generation**: Beautiful, interactive reports with gradient styling
- **JSON Export**: Machine-readable format for data analysis
- **Dual Format Support**: Generate both HTML and JSON simultaneously
- **Auto-Timestamped Files**: Reports automatically named with generation time
- **Statistics Dashboard**: Visual breakdown of all message types

#### User Interface
- **Command-Line Interface**: Full argparse-based CLI with help system
- **Quiet Mode**: Summary-only output for automation
- **Verbose Mode**: Detailed analysis output with all messages
- **Progress Indicators**: Clear feedback during analysis
- **Error Handling**: Graceful handling of malformed files

#### Organization
- **Chronological Sorting**: Most recent messages displayed first
- **Type Grouping**: Messages organized by media type
- **Sender Attribution**: All messages show sender and timestamp
- **Section Separation**: Clear visual separation of View Once vs Omitted Media

### 📚 Documentation

- **README.md**: Comprehensive project overview
- **USAGE.md**: Complete command-line reference guide
- **QUICKSTART.md**: 5-minute quick start tutorial
- **LICENSE**: MIT license with ethical use notice

### 🛠️ Tools & Scripts

- **gui_tool.py**: Graphical user interface (500+ lines)
- **gui.bat / gui.sh**: GUI launchers for Windows/Linux/Mac
- **ephemeral_tool.py**: CLI standalone tool (1200+ lines)
- **analyze.bat / analyze.sh**: CLI launchers
- **requirements.txt**: Dependency documentation (none required!)

### 🎨 Design Decisions

- **Zero Dependencies**: Pure Python standard library only
- **Standalone Operation**: Single file can be distributed independently
- **Cross-Platform**: Works on Windows, Linux, macOS
- **Python 3.6+ Compatible**: Broad compatibility
- **UTF-8 Support**: Handles international characters correctly

### 📊 Capabilities

- Processes 500+ message chats in seconds
- Detects 6 different media types
- Generates professional HTML reports
- Exports JSON for automation
- Handles empty/viewed View Once messages
- Preserves all metadata (date, time, sender)

### 🔧 Technical Implementation

- **Regex Pattern Matching**: Multiple patterns for format variations
- **Datetime Parsing**: Flexible date/time format support
- **HTML Templating**: Inline CSS with gradient designs
- **Error Recovery**: Continues processing despite malformed lines
- **Memory Efficient**: Streams large files without loading all into memory

## Development History

### Pre-1.0 Development

#### v0.5 (2025-11-12)
- Initial parser prototype
- Basic View Once detection
- Console output only

#### v0.6 (2025-11-12)
- Added HTML report generation
- Implemented media type detection
- Unicode bug fixes

#### v0.7 (2025-11-13)
- Added empty message detection
- Reorganized report sections
- Improved classification logic

#### v0.8 (2025-11-13)
- Added chronological sorting
- Separated confirmed vs possible View Once
- Unknown types moved to main section

#### v0.9 (2025-11-13)
- Created standalone tool
- Added CLI argument parsing
- JSON export support
- Comprehensive documentation

#### v1.0 (2025-11-13)
- Production release
- Added launcher scripts
- Complete documentation
- MIT license

## Future Roadmap

### v1.1 (Planned)
- [ ] Database decryption support
- [ ] Direct .db.crypt14 file analysis
- [ ] Timeline visualization
- [ ] Search/filter functionality

### v1.2 (Planned)
- [ ] GUI interface with tkinter
- [ ] Batch processing of multiple chats
- [ ] Export to PDF
- [ ] Statistics graphs

### v2.0 (Planned)
- [ ] Signal message support
- [ ] Telegram chat analysis
- [ ] Advanced correlation engine
- [ ] Machine learning classification

## Statistics

**Lines of Code**: ~1,700  
**Files Created**: 11 (GUI + CLI + docs + scripts)  
**Documentation Pages**: 3 major guides  
**Dependencies**: 0 external (tkinter included in Python)  
**Python Version**: 3.6+  
**Interfaces**: 2 (GUI + CLI)  
**Test Coverage**: Manual testing with real data  

## Contributors

- **Akshay1306** - Initial development and documentation

## Acknowledgments

- WhatsApp for their export format
- Python community for standard library
- Users providing feedback during development

---

*For questions or issues, visit: https://github.com/Akshay1306/ephemeral-message-recovery*
