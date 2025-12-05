# Commands Reference for Appendix B: Screenshots and Outputs

## Complete Command Guide for Ephemeral Message Recovery Tool

---

## Figure B.1: Tool Execution Screenshot

### Command-Line Interface (CLI) Execution

#### Basic Analysis Command
```powershell
python ephemeral_tool.py real_data/chat.txt
```

**Expected Output:**
```
=== WhatsApp Ephemeral Message Recovery Tool ===

Processing file: real_data/chat.txt

Analysis Results:
─────────────────────────────────────────────────────────────

Total Messages Parsed: 532
View Once Messages Found: 6
Omitted Media References: 67
Deleted Messages: 6

View Once Messages (Newest First):
═══════════════════════════════════════════════════════════

[1] Date: 11/11/2025, 11:48 PM
    Sender: my airtel
    Content: <This message was deleted>
    Media Type: Image
    Status: Viewed (empty content)

[2] Date: 11/11/2025, 11:47 PM
    Sender: Vaibhav Sharma
    Content: <Media omitted>
    Media Type: Image
    Status: Omitted (content not available)

[3] Date: 11/11/2025, 11:46 PM
    Sender: Aman Singh
    Content: <Media omitted>
    Media Type: Video
    Status: Omitted (content not available)

... (additional results)

Analysis complete! Results saved to: reports/analysis_report_20251118_143025.html
```

---

#### Verbose Mode with JSON Export
```powershell
python ephemeral_tool.py real_data/chat.txt --verbose --format json
```

**Expected Output:**
```
======================================================================
WhatsApp Chat Export Analyzer
Ephemeral Message Recovery Tool
Version 1.0.0
======================================================================

[VERBOSE] Mode: Detailed progress tracking enabled
[VERBOSE] Input file: real_data/chat.txt
[VERBOSE] Output format: json
[VERBOSE] Working directory: D:\Projects\ephemeral-message-recovery

[VERBOSE] File size: 231,013 bytes (225.60 KB)
[VERBOSE] Starting message parsing...

Processing file: real_data/chat.txt
[VERBOSE] Parsing completed successfully
[VERBOSE] Found 532 total messages
[VERBOSE] Found 73 View Once/Omitted messages
[VERBOSE] Found 6 deleted messages

Analysis Results:
─────────────────────────────────────────────────────────────

Total Messages Parsed: 532
View Once Messages Found: 6
Omitted Media References: 67
Deleted Messages: 6

JSON report saved to: reports/forensic_report_20251118_143025.json
HTML report saved to: reports/forensic_report_20251118_143025.html
```

---

#### Quiet Mode (Minimal Output)
```powershell
python ephemeral_tool.py real_data/chat.txt --quiet
```

**Expected Output:**
```
View Once Messages: 6
Omitted Media: 67
Deleted Messages: 6
Report: reports/analysis_report_20251118_143025.html
```

---

#### Custom Output Directory
```powershell
python ephemeral_tool.py real_data/chat.txt --output my_reports
```

**Expected Output:**
```
=== WhatsApp Ephemeral Message Recovery Tool ===

Processing file: real_data/chat.txt

Analysis Results:
─────────────────────────────────────────────────────────────

Total Messages Parsed: 532
View Once Messages Found: 6
Omitted Media References: 67
Deleted Messages: 6

Analysis complete! Results saved to: my_reports/analysis_report_20251118_143025.html
```

---

### Original Parser Execution

#### Using parse_export.py
```powershell
python parse_export.py real_data/chat.txt
```

**Expected Output:**
```
=== WhatsApp View Once Message Recovery ===

Processing file: real_data/chat.txt

✓ File opened successfully
✓ Parsing messages...
✓ Found 532 total messages
✓ Identified 6 View Once messages
✓ Detected 67 omitted media references
✓ Found 6 deleted messages

─────────────────────────────────────────────────────────────
Summary Statistics:
─────────────────────────────────────────────────────────────
Total Messages: 532
View Once Messages: 6
Omitted Media: 67
Deleted Messages: 6

─────────────────────────────────────────────────────────────
View Once Message Details (Newest First):
─────────────────────────────────────────────────────────────

[1] 11/11/2025, 11:48 PM - my airtel
    Content: <This message was deleted>
    Type: Image
    Status: Viewed (empty)

[2] 11/11/2025, 11:47 PM - Vaibhav Sharma
    Content: <Media omitted>
    Type: Image
    Status: Omitted

[3] 11/11/2025, 11:46 PM - Aman Singh
    Content: <Media omitted>
    Type: Video
    Status: Omitted

... (continuing for all 6 messages)

─────────────────────────────────────────────────────────────
✓ HTML report generated: reports/analysis_report.html
─────────────────────────────────────────────────────────────

Analysis Complete!
```

---

## Figure B.2: HTML Report Screenshot

### Generating HTML Report
```powershell
python ephemeral_tool.py real_data/chat.txt --format html
```

**HTML Report Content (reports/analysis_report_TIMESTAMP.html):**

The HTML report contains:

1. **Header Section** (Gradient Background: Blue to Purple)
   - Title: "WhatsApp Ephemeral Message Recovery Report"
   - Generation timestamp
   - File analyzed path

2. **Summary Statistics Card**
   ```
   Summary Statistics
   ═══════════════════════════════════════
   Total Messages Parsed: 532
   View Once Messages: 6
   Omitted Media References: 67
   Deleted Messages: 6
   Analysis Date: November 18, 2025, 14:30:25
   ```

3. **View Once Messages Section**
   - 6 message cards with:
     * Sequential numbering [1] to [6]
     * Date/time (e.g., "11/11/2025, 11:48 PM")
     * Sender name (e.g., "my airtel")
     * Content status
     * Media type badge (colored)
     * Detection reason

4. **Styling Features**
   - Gradient header (linear-gradient(135deg, #667eea 0%, #764ba2 100%))
   - Card shadows and hover effects
   - Color-coded media type badges:
     * Image: Blue (#3498db)
     * Video: Red (#e74c3c)
     * Audio: Green (#2ecc71)
     * Document: Orange (#e67e22)
   - Responsive design
   - Clean typography (Segoe UI)

### Opening HTML Report
```powershell
# Windows
start reports/analysis_report_20251118_143025.html

# Or directly from tool
python ephemeral_tool.py real_data/chat.txt
# Then open the generated HTML file in browser
```

---

## Figure B.3: Analysis Results Screenshot

### GUI Mode Execution

#### Launching GUI
```powershell
python gui_tool.py
```

**GUI Window Components:**

1. **Title Bar**: "WhatsApp Ephemeral Message Recovery Tool"

2. **File Selection Section**:
   - Label: "Select Chat Export File:"
   - Entry field showing: "real_data/chat.txt"
   - "Browse..." button

3. **Action Buttons**:
   - "Analyze Chat" button (enabled when file selected)
   - "Clear Results" button
   - "Help" button
   - "Exit" button

4. **Results Display Area**:
   ```
   ═══════════════════════════════════════════════════════════════
   ANALYSIS RESULTS
   ═══════════════════════════════════════════════════════════════

   📊 SUMMARY STATISTICS
   ───────────────────────────────────────────────────────────────
   Total Messages Parsed: 532
   View Once Messages Found: 6
   Omitted Media References: 67
   Deleted Messages: 6
   
   ═══════════════════════════════════════════════════════════════
   🔍 VIEW ONCE MESSAGES (Newest First)
   ═══════════════════════════════════════════════════════════════

   [1] 📅 11/11/2025, 11:48 PM
       👤 Sender: my airtel
       💬 Content: <This message was deleted>
       📷 Media Type: Image
       ✓ Status: Viewed (empty content)
       ─────────────────────────────────────────────────────────

   [2] 📅 11/11/2025, 11:47 PM
       👤 Sender: Vaibhav Sharma
       💬 Content: <Media omitted>
       🖼️ Media Type: Image
       ⚠️ Status: Omitted (content not available)
       ─────────────────────────────────────────────────────────

   ... (continuing for all 6 messages)

   ═══════════════════════════════════════════════════════════════
   ✅ Analysis complete!
   📄 HTML Report: reports/analysis_report_20251118_143025.html
   📋 JSON Report: reports/analysis_report_20251118_143025.json
   ═══════════════════════════════════════════════════════════════
   ```

5. **Status Bar** (bottom):
   - "Ready" or "Analyzing..." or "Analysis Complete!"

---

### Launcher Scripts

#### Windows Batch Files

**GUI Launcher (gui.bat):**
```powershell
.\gui.bat
```
Launches the graphical interface directly.

**Analysis Launcher (analyze.bat):**
```powershell
.\analyze.bat
```
Prompts for file path and runs CLI analysis.

**Example analyze.bat execution:**
```
Enter path to WhatsApp chat export file: real_data/chat.txt

=== WhatsApp Ephemeral Message Recovery Tool ===

Processing file: real_data/chat.txt
... (standard output follows)
```

---

## Complete Testing Sequence

### Full Test Suite
```powershell
# Run all tests
python test_all.py
```

**Expected Output:**
```
=== Running Ephemeral Message Recovery Tool Tests ===

Test 1: Basic CLI Analysis
────────────────────────────────────────────────────────────
✓ Command executed successfully
✓ Found 6 View Once messages
✓ HTML report generated

Test 2: JSON Export
────────────────────────────────────────────────────────────
✓ JSON file created
✓ Valid JSON structure
✓ Contains all required fields

Test 3: Original Parser
────────────────────────────────────────────────────────────
✓ Parser executed successfully
✓ Correct message count: 532
✓ Correct View Once count: 6

Test 4: Media Type Detection
────────────────────────────────────────────────────────────
✓ Image detection: PASS
✓ Video detection: PASS
✓ Audio detection: PASS
✓ Document detection: PASS

Test 5: Unicode Handling
────────────────────────────────────────────────────────────
✓ U+202F (narrow space) handled
✓ U+00A0 (non-breaking space) handled
✓ Multiline messages parsed correctly

═══════════════════════════════════════════════════════════
All tests passed! ✓
═══════════════════════════════════════════════════════════
```

---

## Performance Benchmarking

### Timing Analysis
```powershell
# Windows PowerShell timing
Measure-Command { python ephemeral_tool.py real_data/chat.txt }
```

**Expected Output:**
```
Days              : 0
Hours             : 0
Minutes           : 0
Seconds           : 1
Milliseconds      : 847
Ticks             : 18470000
TotalDays         : 2.13773148148148E-05
TotalHours        : 0.000513055555555556
TotalMinutes      : 0.0307833333333333
TotalSeconds      : 1.847
TotalMilliseconds : 1847
```

---

## Screenshots Capture Guide

### For Figure B.1: Tool Execution Screenshot
**Capture Command Line Output:**
```powershell
# Run the command
python ephemeral_tool.py real_data/chat.txt --verbose

# Screenshot should show:
# - Full terminal window
# - Command at top
# - Complete output with statistics
# - File path confirmation
# - Report generation message
```

### For Figure B.2: HTML Report Screenshot
**Capture Browser View:**
```powershell
# Generate and open report
python ephemeral_tool.py real_data/chat.txt
start reports/analysis_report_20251118_143025.html

# Screenshot should show:
# - Browser window with full HTML report
# - Gradient header visible
# - Summary statistics card
# - At least 2-3 message cards
# - Media type badges with colors
# - Professional styling
```

### For Figure B.3: Analysis Results Screenshot
**Capture GUI Application:**
```powershell
# Launch GUI
python gui_tool.py

# Steps for screenshot:
# 1. Click "Browse" and select real_data/chat.txt
# 2. Click "Analyze Chat"
# 3. Wait for results to display
# 4. Screenshot should show:
#    - Full application window
#    - File path in entry field
#    - Complete results in text area
#    - All buttons visible
#    - Status bar showing "Analysis Complete!"
```

---

## Report Files Generated

After running the commands, you'll have:

```
reports/
├── analysis_report_20251118_143025.html      # HTML report (styled)
├── forensic_report_20251118_143025.json      # JSON report (structured)
├── forensic_report_20251118_143025.txt       # Text report (plain)
└── analysis_report.html                       # Default report name
```

---

## Command Summary Table

| Command | Purpose | Output Type | Figure Reference |
|---------|---------|-------------|------------------|
| `python ephemeral_tool.py real_data/chat.txt` | Basic analysis | Console + HTML | B.1 |
| `python ephemeral_tool.py real_data/chat.txt --verbose` | Detailed analysis | Console + HTML | B.1 |
| `python ephemeral_tool.py real_data/chat.txt --format json` | JSON export | Console + JSON | B.3 |
| `python parse_export.py real_data/chat.txt` | Original parser | Console + HTML | B.1 |
| `python gui_tool.py` | GUI interface | GUI Window | B.3 |
| `.\gui.bat` | Quick GUI launch | GUI Window | B.3 |
| `.\analyze.bat` | Interactive CLI | Console + HTML | B.1 |
| `start reports/*.html` | View report | Browser | B.2 |

---

## Notes for Dissertation Appendix

### Recommended Screenshot Specifications:
- **Resolution**: 1920x1080 or higher
- **Format**: PNG (for clarity)
- **Cropping**: Include relevant UI elements only
- **Annotations**: Add arrows/labels if needed for clarity

### Figure Captions:
- **Figure B.1**: "Command-line execution showing message parsing and statistics output"
- **Figure B.2**: "HTML report displaying View Once messages with gradient styling and media type classification"
- **Figure B.3**: "GUI application showing interactive analysis results with emoji icons and formatted output"

### Quality Checklist:
✓ Text is readable at print size
✓ Colors display correctly
✓ No sensitive personal information visible
✓ Timestamp shows current date/time
✓ All statistics match documented results
✓ File paths are visible and correct

---

**End of Commands Reference**
