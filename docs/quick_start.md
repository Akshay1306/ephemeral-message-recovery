# Quick Start Guide

## Installation

**Requirements:**
- Python 3.8 or higher
- No external dependencies (uses built-in sqlite3)

**Setup:**
```bash
git clone [your-repo]
cd ephemeral-message-recovery
```

That's it! No pip install needed yet.

---

## Running the Tool

### Option 1: Demo Mode (Easiest)
```bash
python demo.py
```

This runs a demonstration with sample data. Good for testing and presentations.

### Option 2: Direct Parser
```bash
python src/sqlite_parser.py
```

This analyzes the sample database in `test_data/`

### Option 3: Analyze Your Own Database

**For Android (requires ADB):**
```bash
adb pull /data/data/com.whatsapp/databases/msgstore.db ./my_data/
```

Then update the path in your code and run.

---

## Understanding the Output

**What you'll see:**
```
[+] Found 3 View Once messages
[!] 2 were already viewed (marked as 'deleted')
```

**What this means:**
- The tool found messages that apps claim are "deleted"
- But the database records still exist
- This is what can be recovered!

---

## Troubleshooting

**"No database connection"**
- Make sure the database file exists
- Check the file path is correct

**"Could not query messages"**
- Database might be from a different app version
- Check that it's actually a WhatsApp database

---

**Last updated:** October 28, 2024