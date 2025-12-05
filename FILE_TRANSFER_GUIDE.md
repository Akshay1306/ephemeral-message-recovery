# WhatsApp Database Extraction via File Transfer

## Step-by-Step Guide (No USB Debugging Required)

### Step 1: Install File Manager on Your Phone

Download one of these apps from Google Play Store:
- **Solid Explorer** (Recommended - has root access option)
- **X-plore File Manager** (Free, dual-pane interface)
- **Total Commander** (Advanced features)
- **FX File Explorer** (Simple interface)

### Step 2: Locate WhatsApp Database Files

Open your file manager and navigate to **one of these locations**:

#### Location 1 (Android 11+):
```
/sdcard/Android/media/com.whatsapp/WhatsApp/Databases/
```

#### Location 2 (Older Android):
```
/sdcard/WhatsApp/Databases/
```

#### Location 3 (Internal - Requires Root):
```
/data/data/com.whatsapp/databases/
```

### Step 3: Files to Copy

Look for these files (copy ALL you find):

**Main Database:**
- `msgstore.db` - Current unencrypted database
- `msgstore.db.crypt15` - Latest encrypted backup
- `msgstore.db.crypt14` - Older encrypted backup

**Decryption Key (if encrypted):**
- Navigate to: `/data/data/com.whatsapp/files/`
- Look for: `key` (no extension)

**Note:** The unencrypted `msgstore.db` is what WhatsApp actively uses. Encrypted backups are older snapshots.

### Step 4: Transfer Files to PC

Choose your preferred method:

#### Method A: USB Cable (Easiest - No debugging needed)
1. Connect phone to PC via USB
2. On phone, select "File Transfer" or "MTP" mode (not "Charging only")
3. On PC, open "This PC" → Your phone name
4. Navigate to the database location
5. Copy files to: `D:\Projects\ephemeral-message-recovery\real_data\signal_data\database\`

#### Method B: Cloud Storage
1. In file manager, select the database files
2. Use "Share" option → Upload to Google Drive/Dropbox
3. Download from PC to: `D:\Projects\ephemeral-message-recovery\real_data\signal_data\database\`

#### Method C: WiFi Transfer (Solid Explorer)
1. In Solid Explorer, tap menu → "Network" → "FTP Server"
2. Tap "START" - it will show an address like `ftp://192.168.x.x:xxxx`
3. On PC, open File Explorer and enter that address
4. Navigate to database folder and copy files

#### Method D: WiFi Direct Apps
Install apps like:
- **Send Anywhere** - Uses QR code
- **ShareIt** - Direct WiFi connection
- **Snapdrop** (web-based - open snapdrop.net on both devices)

### Step 5: Verify Files on PC

After transfer, check you have the files:

```powershell
# Run this in PowerShell
Get-ChildItem "D:\Projects\ephemeral-message-recovery\real_data\signal_data\database\" -File
```

You should see:
- `msgstore.db` (largest file, usually 10-100+ MB)
- Or `msgstore.db.crypt15` if encrypted

### Step 6: Analyze the Database

#### If you have msgstore.db (unencrypted):
```powershell
# We'll create a script to analyze it
python analyze_whatsapp_db.py real_data/signal_data/database/msgstore.db
```

#### If you have encrypted backups (.crypt15):
```powershell
# First decrypt it (you need the 'key' file)
python decrypt_whatsapp.py real_data/signal_data/database/msgstore.db.crypt15 real_data/signal_data/database/key msgstore_decrypted.db

# Then analyze
python analyze_whatsapp_db.py msgstore_decrypted.db
```

## Troubleshooting

### "Can't find the Databases folder"
- Make sure WhatsApp is installed and you've created backups
- Go to WhatsApp → Settings → Chats → Chat backup → BACK UP
- Try alternate location: `/sdcard/WhatsApp/Databases/`

### "Permission denied" or folder empty
- Some Android versions restrict access
- Try using a file manager with root access (Solid Explorer with root plugin)
- Alternative: Use WhatsApp's built-in export feature instead

### "USB not working"
- Change USB mode on phone: Swipe down notification → Tap "USB" → Select "File Transfer"
- Try different USB cable (some cables are charge-only)
- Install phone manufacturer's USB drivers on PC

### "Files are too large to transfer"
- Compress first: Select files → Archive → ZIP
- Or use cloud storage with free space
- Or transfer just the most recent backup

## Security Notes

⚠️ **Important:** WhatsApp database contains ALL your messages!
- Keep files secure
- Don't share the database or key files
- Delete from cloud storage after downloading
- The encryption key should never leave your device normally

## What's Next?

Once you have the database file, I'll create a script to:
1. ✅ Extract View Once message metadata
2. ✅ Identify deleted message timestamps
3. ✅ Show media types (image/video/audio)
4. ✅ Generate detailed forensic report

**Note:** This will give you MUCH more information than chat exports, including:
- Exact file types and sizes
- Original filenames before deletion
- Thumbnail data (sometimes)
- Message edit history
- Precise deletion timestamps
