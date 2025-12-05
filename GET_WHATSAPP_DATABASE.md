# 📱 How to Get Your WhatsApp Database for Analysis

## ⚡ Quick Start Guide

### Prerequisites
- Android phone with WhatsApp installed
- USB cable
- ADB (Android Debug Bridge) installed on your PC

---

## 🔧 Setup ADB (One-Time Setup)

### Option 1: Install Platform Tools (Recommended)

1. **Download ADB Platform Tools:**
   - Visit: https://developer.android.com/tools/releases/platform-tools
   - Download the Windows version
   - Extract the ZIP file to `C:\platform-tools\`

2. **Add to PATH (Optional):**
   ```powershell
   # Run as Administrator
   [Environment]::SetEnvironmentVariable("Path", $env:Path + ";C:\platform-tools", "Machine")
   ```

3. **Verify Installation:**
   ```powershell
   adb version
   ```

### Option 2: Quick Test (No Installation)
```powershell
# Download portable version
# Run directly from the folder
cd C:\platform-tools
.\adb.exe version
```

---

## 📲 Enable USB Debugging on Your Phone

### For Most Android Phones:

1. **Enable Developer Options:**
   - Go to: **Settings** → **About Phone**
   - Find **Build Number** (might be under "Software Information")
   - Tap **Build Number** 7 times rapidly
   - You'll see: "You are now a developer!"

2. **Enable USB Debugging:**
   - Go back to **Settings** → **Developer Options**
   - Turn on **USB Debugging**
   - Confirm the prompt

3. **Disable USB Debugging Protection (if present):**
   - Some phones have "USB Debugging Protection"
   - Turn this OFF temporarily

---

## 🔌 Connect and Authorize

1. **Connect Phone to PC via USB**
   - Use a data cable (not charge-only)

2. **Authorize PC on Phone:**
   ```powershell
   adb devices
   ```
   - Check your phone screen
   - Tap "Allow" on the authorization prompt
   - Check "Always allow from this computer"

3. **Verify Connection:**
   ```powershell
   adb devices
   ```
   Should show:
   ```
   List of devices attached
   ABC123DEF456    device
   ```

---

## 📥 Extract WhatsApp Database Files

### Method 1: Direct Copy (Requires Root or Backup)

```powershell
# Navigate to your project directory
cd D:\Projects\ephemeral-message-recovery

# Create a folder for your database
mkdir my_whatsapp_db

# Try direct pull (works if phone is rooted or has accessible storage)
adb pull /data/data/com.whatsapp/databases/msgstore.db ./my_whatsapp_db/msgstore.db
adb pull /data/data/com.whatsapp/databases/msgstore.db-wal ./my_whatsapp_db/msgstore.db-wal
```

**If you get "Permission denied"** → Use Method 2 below

### Method 2: Via Android Backup (No Root Required) ⭐ **RECOMMENDED**

```powershell
# Create backup of WhatsApp data
adb backup -f whatsapp-backup.ab -noapk com.whatsapp
```

**On your phone:**
- You'll see a backup prompt
- DO NOT set a password (leave blank)
- Tap "Back up my data"
- Wait for completion

**Extract the backup:**

```powershell
# Download Android Backup Extractor
# https://github.com/nelenkov/android-backup-extractor/releases

# Extract the backup
java -jar abe.jar unpack whatsapp-backup.ab whatsapp-backup.tar

# Extract TAR (use 7-Zip or WinRAR)
# The database will be in:
# whatsapp-backup\apps\com.whatsapp\db\msgstore.db
```

### Method 3: From Local Phone Backup

WhatsApp automatically creates local backups:

```powershell
# Check if backups exist
adb shell ls /sdcard/WhatsApp/Databases/

# Pull the most recent backup
adb pull /sdcard/WhatsApp/Databases/msgstore.db.crypt15 ./my_whatsapp_db/msgstore.db.crypt15

# Pull the encryption key (requires root or backup)
adb pull /data/data/com.whatsapp/files/key ./my_whatsapp_db/key
```

**These files are encrypted!** You'll need to decrypt them (see below).

---

## 🔓 Decrypt Encrypted Backups (If Needed)

If you have `.crypt14` or `.crypt15` files:

### Quick Decrypt Script

Save this as `decrypt_whatsapp.py`:

```python
from Crypto.Cipher import AES
import sys

def decrypt_database(key_file, encrypted_file, output_file):
    # Read encryption key
    with open(key_file, 'rb') as f:
        key_data = f.read()
        key = key_data[-32:]  # Last 32 bytes
    
    # Read encrypted database
    with open(encrypted_file, 'rb') as f:
        # Skip header (varies by version)
        if encrypted_file.endswith('.crypt14'):
            f.read(51)
        elif encrypted_file.endswith('.crypt15'):
            f.read(67)
        
        iv = f.read(16)  # Initialization vector
        encrypted_data = f.read()
    
    # Decrypt
    cipher = AES.new(key, AES.MODE_GCM, nonce=iv)
    decrypted = cipher.decrypt_and_verify(encrypted_data[:-16], encrypted_data[-16:])
    
    # Save decrypted database
    with open(output_file, 'wb') as f:
        f.write(decrypted)
    
    print(f"✅ Decrypted: {output_file}")

# Usage
if __name__ == "__main__":
    decrypt_database(
        'my_whatsapp_db/key',
        'my_whatsapp_db/msgstore.db.crypt15',
        'my_whatsapp_db/msgstore.db'
    )
```

Run it:
```powershell
pip install pycryptodome
python decrypt_whatsapp.py
```

---

## 🔍 Analyze the Database

Once you have `msgstore.db`:

### Option 1: Quick Scan
```powershell
python recovery_tool.py --cli quick-scan --db my_whatsapp_db/msgstore.db
```

### Option 2: Full Analysis
```powershell
python recovery_tool.py --cli analyze --db my_whatsapp_db/msgstore.db --app whatsapp
```

### Option 3: With WAL File (More Recovery)
```powershell
python recovery_tool.py --cli analyze --db my_whatsapp_db/msgstore.db --app whatsapp --include-wal
```

### Option 4: Generate HTML Report
```powershell
python recovery_tool.py --cli analyze --db my_whatsapp_db/msgstore.db --app whatsapp --report recovered_messages.html --format html
```

---

## 📦 Extract Cache Files (For View Once Media)

```powershell
# Pull WhatsApp cache directory
adb pull /data/data/com.whatsapp/cache ./my_whatsapp_db/cache/

# Analyze cache
python recovery_tool.py --cli analyze-cache --cache-dir ./my_whatsapp_db/cache/
```

---

## 🎯 Complete Workflow Example

```powershell
# 1. Setup
cd D:\Projects\ephemeral-message-recovery
mkdir my_whatsapp_db

# 2. Check ADB connection
adb devices

# 3. Pull database
adb pull /data/data/com.whatsapp/databases/msgstore.db ./my_whatsapp_db/msgstore.db
adb pull /data/data/com.whatsapp/databases/msgstore.db-wal ./my_whatsapp_db/msgstore.db-wal

# 4. Pull cache
adb pull /data/data/com.whatsapp/cache ./my_whatsapp_db/cache/

# 5. Analyze everything
python recovery_tool.py --cli analyze --db my_whatsapp_db/msgstore.db --app whatsapp --include-wal

# 6. Generate report
python recovery_tool.py --cli analyze --db my_whatsapp_db/msgstore.db --app whatsapp --report my_recovery_report.html --format html
```

---

## ⚠️ Troubleshooting

### "adb: device unauthorized"
- Check phone for authorization popup
- Re-run: `adb devices`

### "adb: no devices/emulators found"
- Check USB cable (must support data, not just charging)
- Try different USB port
- Enable USB Debugging again

### "Permission denied" when pulling database
- Phone needs to be rooted, OR
- Use Method 2 (Android Backup), OR
- Use WhatsApp's local backup (encrypted)

### "Database is locked"
- Close WhatsApp on phone
- Try again

### "Database is encrypted"
- You have a `.crypt14` or `.crypt15` file
- You need the encryption key from `/data/data/com.whatsapp/files/key`
- Use the decrypt script above

---

## 🎓 What You'll Recover

✅ **From Database:**
- View Once message indicators
- Deleted message timestamps
- Sender/receiver information
- Media file references
- Message types

✅ **From WAL Files:**
- Recently deleted messages (last few hours/days)
- Uncommitted transactions
- Fresh View Once messages

✅ **From Cache:**
- Thumbnail images
- View Once media (before viewing)
- Temporary files

---

## 📚 Next Steps

1. **Try the demo first:**
   ```powershell
   python demo.py
   python demo_advanced.py
   ```

2. **Extract your database** (follow steps above)

3. **Run analysis:**
   ```powershell
   python recovery_tool.py --cli analyze --db your_msgstore.db --app whatsapp
   ```

4. **View results** in the generated HTML report

---

## ⚖️ Legal Notice

- Only analyze databases you own
- Do not access others' data without permission
- For educational and personal data recovery purposes only
- Comply with local laws and regulations
