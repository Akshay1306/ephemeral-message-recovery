# 📖 How to Use the Ephemeral Message Recovery Tool

## Quick Reference Guide for WhatsApp Database Analysis

### Prerequisites

1. **Get WhatsApp Database Files**
   - `msgstore.db` (main database)
   - `msgstore.db-wal` (Write-Ahead Log - contains recent changes)
   - Optional: `msgstore.db-shm` (shared memory file)

### Extraction Methods

#### Method 1: Android Backup (No Root Required)
```powershell
# 1. Enable USB Debugging on your Android phone
# 2. Connect phone to PC via USB
# 3. Run ADB backup command
adb backup -f whatsapp-backup.ab -noapk com.whatsapp

# 4. Extract the backup (use Android Backup Extractor tool)
# The database will be in: apps/com.whatsapp/db/msgstore.db
```

#### Method 2: Local Backup (From Phone Storage)
```powershell
# WhatsApp creates local backups automatically
# Location: /sdcard/WhatsApp/Databases/
# Files are encrypted (.crypt14 or .crypt15)

# Pull the encrypted backup
adb pull /sdcard/WhatsApp/Databases/msgstore.db.crypt15
```

#### Method 3: Rooted Phone (Direct Access)
```powershell
# Direct access to app data (requires root)
adb pull /data/data/com.whatsapp/databases/msgstore.db
adb pull /data/data/com.whatsapp/databases/msgstore.db-wal
```

#### Method 4: WhatsApp Cache Files
```powershell
# View Once media might be cached here (before viewing)
adb pull /data/data/com.whatsapp/cache/
adb pull /sdcard/WhatsApp/.Shared/
```

---

## Using the Recovery Tool

### Option 1: GUI Mode (Easiest)

```powershell
python recovery_tool.py
```

Then:
1. Select your database file (`msgstore.db`)
2. Choose application type (WhatsApp)
3. Click "Analyze"
4. View results and generate report

### Option 2: CLI Mode (Advanced)

#### Quick Scan
```powershell
python recovery_tool.py --cli quick-scan --db msgstore.db
```

#### Full Analysis with WAL File
```powershell
python recovery_tool.py --cli analyze --db msgstore.db --app whatsapp --include-wal
```

#### Generate HTML Report
```powershell
python recovery_tool.py --cli analyze --db msgstore.db --app whatsapp --report analysis_report.html --format html
```

#### Analyze Cache Directory
```powershell
python recovery_tool.py --cli analyze-cache --cache-dir ./WhatsApp/cache/
```

---

## What Can Be Recovered?

### From Database Files (`msgstore.db`)

✅ **Recoverable:**
- Deleted message metadata (timestamps, sender/receiver)
- Message text (if not encrypted/wiped)
- View Once message indicators
- Media references (file paths, even if media is gone)
- Conversation structure

❌ **Not Directly Recoverable:**
- Media content that was never downloaded
- Messages encrypted with keys you don't have
- Data completely overwritten by SQLite VACUUM

### From WAL Files (`msgstore.db-wal`)

✅ **Highly Recoverable:**
- Recent transactions not yet committed to main DB
- Deleted messages from last few hours/days
- View Once messages before they expired
- Uncommitted changes

### From Cache Files

✅ **Sometimes Recoverable:**
- View Once photos/videos (before viewing)
- Thumbnail images
- Temporary media files
- Decryption artifacts

---

## Decrypting WhatsApp Backups

If you have encrypted backups (`.crypt14`, `.crypt15`):

### Get the Encryption Key

**Method 1: Rooted Phone**
```powershell
adb pull /data/data/com.whatsapp/files/key
```

**Method 2: Extract from Backup**
```powershell
# Key is in /data/data/com.whatsapp/files/key
# Use Android Backup Extractor to get it
```

### Decrypt the Database

Use a WhatsApp decryption tool:

```powershell
# Install omni-crypt (Python tool)
pip install pycryptodome

# Decrypt
python -c "
import sys
from Crypto.Cipher import AES

# Read key and encrypted DB
with open('key', 'rb') as f:
    key = f.read()[-32:]  # Last 32 bytes

with open('msgstore.db.crypt15', 'rb') as f:
    f.read(67)  # Skip header
    iv = f.read(16)
    encrypted = f.read()

# Decrypt
cipher = AES.new(key, AES.MODE_GCM, iv)
decrypted = cipher.decrypt(encrypted[:-16])

# Save
with open('msgstore.db', 'wb') as f:
    f.write(decrypted)
"
```

Or use existing tools:
- **WhatsApp Viewer** (GUI tool)
- **omni-crypt** (Python)
- **wa-crypt-tools** (GitHub)

---

## Example Workflow

### Complete Analysis Pipeline

```powershell
# 1. Extract database from phone
adb pull /data/data/com.whatsapp/databases/msgstore.db
adb pull /data/data/com.whatsapp/databases/msgstore.db-wal

# 2. Extract cache (for View Once media)
adb pull /data/data/com.whatsapp/cache/ -r

# 3. Run quick scan
python recovery_tool.py --cli quick-scan --db msgstore.db

# 4. Full analysis with WAL
python recovery_tool.py --cli analyze --db msgstore.db --app whatsapp --include-wal

# 5. Analyze cache separately
python recovery_tool.py --cli analyze-cache --cache-dir ./cache/

# 6. Generate comprehensive report
python recovery_tool.py --cli analyze --db msgstore.db --app whatsapp --report final_report.html --format html
```

---

## Analyzing Chat Exports (Alternative Method)

If you can't access the database, analyze chat exports:

```powershell
# Export chat from WhatsApp (within the app)
# Then analyze the exported .txt file

python parse_export.py real_data/chat.txt
```

This will identify:
- View Once message indicators
- Deleted message markers  
- Media type classification
- Timestamps and senders

---

## Tips for Better Recovery

1. **Act Fast**: The sooner you extract the database after message deletion, the better
2. **Don't Use WhatsApp**: Continued use can overwrite deleted data
3. **Get the WAL File**: Contains the most recent (and recoverable) data
4. **Check Cache**: View Once media might still be in cache before viewing
5. **Multiple Backups**: Compare older backups with current DB for deleted content

---

## Troubleshooting

### "Database is locked"
```powershell
# Close WhatsApp on the phone first
# Or copy the database while WhatsApp is closed
```

### "Permission denied"
```powershell
# Phone needs to be rooted for direct access
# Or use backup methods instead
```

### "Database is encrypted"
```powershell
# You need the encryption key from /data/data/com.whatsapp/files/key
# Follow the decryption steps above
```

### "No View Once messages found"
```powershell
# View Once messages may be:
# 1. Already removed from database after expiry
# 2. In the WAL file (use --include-wal)
# 3. Only in cache (check cache directory)
```

---

## Legal & Ethical Notice

⚖️ **Important:**
- Only analyze databases you own or have explicit permission to examine
- This tool is for forensic research, data recovery, and educational purposes
- Unauthorized access to others' messages may be illegal
- Always comply with local laws and regulations

---

## Next Steps

1. **Try the demo first:**
   ```powershell
   python demo.py
   ```

2. **Test with sample data:**
   ```powershell
   python demo_advanced.py
   ```

3. **Run on real data:**
   - Extract your WhatsApp database
   - Run the recovery tool
   - Generate forensic report

---

## Need Help?

- Check `README.md` for more details
- See example scripts in `demo.py` and `demo_advanced.py`
- Review test data in `test_data/` directory
- Examine source code in `src/` for technical details
