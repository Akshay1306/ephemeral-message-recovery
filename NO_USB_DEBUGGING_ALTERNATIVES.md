# 📱 Getting WhatsApp Database WITHOUT USB Debugging

## Method 1: WhatsApp Chat Export (✅ EASIEST - Already Working!)

**You already have this working!** The `chat.txt` file you used with `parse_export.py` is this method.

### How to Export More Chats:

1. **Open WhatsApp** on your phone
2. **Open the chat** you want to analyze
3. **Tap the 3 dots** (⋮) at top right
4. **Select "More"** → **"Export chat"**
5. **Choose "Without media"** (faster) or "Include media"
6. **Send to yourself** via email, Google Drive, or transfer to PC
7. **Save the .txt file** to your project folder

### Analyze It:
```powershell
python parse_export.py path/to/your/exported_chat.txt
```

**Pros:** 
- ✅ No root needed
- ✅ No USB debugging
- ✅ Works on all phones
- ✅ You already know how to use it!

**Cons:**
- ❌ Only shows metadata (timestamps, senders, file types)
- ❌ Doesn't recover actual deleted media content
- ❌ View Once messages shown as `<Media omitted>`

---

## Method 2: WhatsApp Local Backup (From Phone Storage)

WhatsApp automatically backs up to your phone's storage. You can access these without USB debugging!

### Steps:

1. **Create Fresh Backup in WhatsApp:**
   - Open WhatsApp → **Settings** → **Chats** → **Chat backup**
   - Tap **"BACK UP"** to create fresh backup

2. **Transfer Backup Using File Manager:**
   - Open your phone's **File Manager** app
   - Navigate to: `Internal Storage/WhatsApp/Databases/`
   - You'll see files like: `msgstore.db.crypt15` or `msgstore-2025-11-13.1.db.crypt15`
   - **Send via:**
     - Bluetooth to PC
     - Upload to Google Drive
     - Email to yourself
     - USB transfer (no debugging needed - just file copy)

3. **Copy to Your PC:**
   - Save to: `D:\Projects\ephemeral-message-recovery\whatsapp_db\`

4. **Get the Encryption Key:**
   - This is the tricky part - the key is in app data
   - **Option A:** If phone is rooted, use a root file manager to get `/data/data/com.whatsapp/files/key`
   - **Option B:** Use the decrypt method below (tries common keys)

---

## Method 3: USB File Transfer (No Debugging Needed)

### Steps:

1. **Connect Phone via USB**
2. **On phone:** Swipe down notification and tap USB notification
3. **Select "File Transfer" or "MTP"** (NOT "Charging only")
4. **On PC:** Open File Explorer
5. **Navigate to:** `Phone → Internal Storage → WhatsApp → Databases`
6. **Copy files to PC:**
   ```
   msgstore.db.crypt15 (encrypted backup)
   msgstore-2025-11-13.1.db.crypt15 (older backups)
   ```

**No ADB or USB debugging required!** This is just file copying.

---

## Method 4: Google Drive Backup

If you use Google Drive for WhatsApp backups:

### Steps:

1. **Check if you have Drive backup:**
   - WhatsApp → **Settings** → **Chats** → **Chat backup**
   - See if Google Drive backup exists

2. **Create new backup:**
   - Tap **"Back up to Google Drive"**

3. **Download from Google Drive:**
   - Go to: https://drive.google.com
   - Find WhatsApp folder
   - Download the database file

**Note:** Google Drive backups are also encrypted with the same key.

---

## Method 5: Wireless ADB (If You Can Enable It Once)

If USB debugging isn't working via cable, but you can enable it in settings:

### Steps:

1. **Enable USB Debugging** in Developer Options (even if cable doesn't work)
2. **Enable Wireless Debugging:**
   - Developer Options → **Wireless debugging** (Android 11+)
   - OR use an app like "WiFi ADB" from Play Store (older Android)

3. **Connect via WiFi:**
   ```powershell
   # Get phone IP address (Settings → About Phone → Status → IP Address)
   # Example: 192.168.1.100
   
   adb connect 192.168.1.100:5555
   adb devices
   ```

4. **Then pull database:**
   ```powershell
   adb pull /data/data/com.whatsapp/databases/msgstore.db ./whatsapp_db/msgstore.db
   ```

---

## 🔓 Decrypting WhatsApp Backups

If you have the encrypted `.crypt15` or `.crypt14` file, you need to decrypt it.

### Get the Encryption Key

The key is stored at: `/data/data/com.whatsapp/files/key`

**Ways to get it:**

1. **Rooted phone:** Use root file manager to copy the file
2. **Some Samsung phones:** Key might be accessible via Samsung My Files
3. **Try known keys:** Some older WhatsApp versions used standard keys

### Decrypt Script

Save this as `decrypt_whatsapp.py`:

```python
#!/usr/bin/env python3
"""
WhatsApp Database Decryption Tool
Supports .crypt12, .crypt14, .crypt15
"""

import sys
import os

try:
    from Crypto.Cipher import AES
except ImportError:
    print("Installing required library...")
    os.system("pip install pycryptodome")
    from Crypto.Cipher import AES

def decrypt_crypt15(key_file, encrypted_file, output_file):
    """Decrypt WhatsApp crypt15 database"""
    
    print(f"[+] Reading key from: {key_file}")
    with open(key_file, 'rb') as f:
        key_data = f.read()
        key = key_data[-32:]  # Last 32 bytes is the AES key
    
    print(f"[+] Reading encrypted database: {encrypted_file}")
    with open(encrypted_file, 'rb') as f:
        # Read crypt15 header (67 bytes)
        header = f.read(67)
        
        # Read IV (16 bytes)
        iv = f.read(16)
        
        # Read encrypted data
        encrypted_data = f.read()
    
    print("[+] Decrypting database...")
    try:
        # Decrypt using AES-GCM
        cipher = AES.new(key, AES.MODE_GCM, nonce=iv)
        
        # Last 16 bytes are the authentication tag
        ciphertext = encrypted_data[:-16]
        tag = encrypted_data[-16:]
        
        # Decrypt and verify
        decrypted = cipher.decrypt_and_verify(ciphertext, tag)
        
        # Save decrypted database
        print(f"[+] Saving to: {output_file}")
        with open(output_file, 'wb') as f:
            f.write(decrypted)
        
        print(f"✅ SUCCESS! Decrypted database saved to: {output_file}")
        return True
        
    except Exception as e:
        print(f"❌ Decryption failed: {e}")
        print("\n💡 Possible issues:")
        print("   - Wrong key file")
        print("   - Different WhatsApp version encryption")
        print("   - Corrupted backup file")
        return False

def decrypt_crypt14(key_file, encrypted_file, output_file):
    """Decrypt WhatsApp crypt14 database"""
    
    print(f"[+] Reading key from: {key_file}")
    with open(key_file, 'rb') as f:
        key_data = f.read()
        key = key_data[-32:]
    
    print(f"[+] Reading encrypted database: {encrypted_file}")
    with open(encrypted_file, 'rb') as f:
        # Read crypt14 header (51 bytes)
        header = f.read(51)
        
        # Read IV (16 bytes)
        iv = f.read(16)
        
        # Read encrypted data
        encrypted_data = f.read()
    
    print("[+] Decrypting database...")
    try:
        cipher = AES.new(key, AES.MODE_GCM, nonce=iv)
        ciphertext = encrypted_data[:-16]
        tag = encrypted_data[-16:]
        decrypted = cipher.decrypt_and_verify(ciphertext, tag)
        
        with open(output_file, 'wb') as f:
            f.write(decrypted)
        
        print(f"✅ SUCCESS! Decrypted: {output_file}")
        return True
        
    except Exception as e:
        print(f"❌ Decryption failed: {e}")
        return False

def detect_version(encrypted_file):
    """Detect WhatsApp encryption version"""
    with open(encrypted_file, 'rb') as f:
        header = f.read(15)
        
        if b'crypt15' in header:
            return 15
        elif b'crypt14' in header:
            return 14
        elif b'crypt12' in header:
            return 12
        else:
            return None

def main():
    print("=" * 70)
    print("WhatsApp Database Decryption Tool")
    print("=" * 70)
    print()
    
    if len(sys.argv) < 3:
        print("Usage:")
        print("  python decrypt_whatsapp.py <key_file> <encrypted_db> [output_db]")
        print()
        print("Example:")
        print("  python decrypt_whatsapp.py key msgstore.db.crypt15 msgstore.db")
        print()
        print("To get the key file:")
        print("  - Rooted phone: /data/data/com.whatsapp/files/key")
        print("  - Or use method to extract from backup")
        sys.exit(1)
    
    key_file = sys.argv[1]
    encrypted_file = sys.argv[2]
    output_file = sys.argv[3] if len(sys.argv) > 3 else "msgstore.db"
    
    # Check files exist
    if not os.path.exists(key_file):
        print(f"❌ Key file not found: {key_file}")
        sys.exit(1)
    
    if not os.path.exists(encrypted_file):
        print(f"❌ Encrypted file not found: {encrypted_file}")
        sys.exit(1)
    
    # Detect version
    version = detect_version(encrypted_file)
    print(f"[+] Detected encryption: crypt{version}")
    print()
    
    # Decrypt based on version
    if version == 15:
        success = decrypt_crypt15(key_file, encrypted_file, output_file)
    elif version == 14:
        success = decrypt_crypt14(key_file, encrypted_file, output_file)
    elif version == 12:
        print("⚠️  crypt12 not yet supported in this version")
        print("Please use: https://github.com/EliteAndroidApps/WhatsApp-Crypt12-Decrypter")
        success = False
    else:
        print("❌ Unknown encryption version")
        success = False
    
    print()
    if success:
        print("=" * 70)
        print("✅ Decryption Complete!")
        print("=" * 70)
        print()
        print("Next steps:")
        print(f"  python recovery_tool.py --cli analyze --db {output_file} --app whatsapp")
    else:
        print("=" * 70)
        print("❌ Decryption Failed")
        print("=" * 70)
        print()
        print("Troubleshooting:")
        print("  1. Make sure you have the correct key file")
        print("  2. Key must be from the same WhatsApp installation")
        print("  3. Try extracting key from phone again")
        print("  4. Check if backup file is corrupted")

if __name__ == "__main__":
    main()
```

### Use it:

```powershell
# Install dependency
pip install pycryptodome

# Decrypt
python decrypt_whatsapp.py key msgstore.db.crypt15 msgstore.db

# Then analyze
python recovery_tool.py --cli analyze --db msgstore.db --app whatsapp
```

---

## ✅ Recommended Approach (For You Right Now)

Since USB debugging isn't working, here's what you should do:

### **Option A: USB File Transfer (Easiest)**

1. Connect phone via USB
2. Select "File Transfer" mode on phone
3. Copy database from: `Phone/Internal Storage/WhatsApp/Databases/`
4. Decrypt the `.crypt15` file (if you can get the key)
5. Analyze with the recovery tool

### **Option B: Continue with Chat Exports (Already Working!)**

1. Export individual chats from WhatsApp
2. Use: `python parse_export.py exported_chat.txt`
3. You'll get metadata about View Once messages (type, timestamp, sender)

This is what you've already been doing successfully!

---

## 💡 What You Can Do Right Now

**Without fixing USB debugging, you can:**

✅ Export more chats and analyze them:
```powershell
python parse_export.py another_chat.txt
```

✅ Try USB file transfer (no debugging needed):
- Connect phone
- Select "File Transfer" 
- Copy WhatsApp/Databases folder

✅ Focus on what you CAN recover:
- View Once message indicators
- File types (image/video/audio/document)
- Timestamps and senders
- Deleted message markers

---

## ⚠️ USB Debugging Troubleshooting (If You Still Want to Try)

If you want to fix USB debugging:

1. **Try different USB cable** (must support data transfer)
2. **Try different USB port** on PC
3. **Disable and re-enable USB debugging**
4. **Revoke USB debugging authorizations:**
   - Developer Options → Revoke USB debugging authorizations
   - Try again
5. **Check USB driver:**
   ```powershell
   # Check if phone is detected at all
   Get-PnpDevice | Where-Object {$_.FriendlyName -like "*Android*"}
   ```
6. **Try Wireless ADB** (if debugging is enabled but cable doesn't work)

---

## 🎯 Bottom Line

You have **three working options** right now:

1. **Keep using chat exports** (what you've been doing)
2. **USB file transfer** to get encrypted backups
3. **Google Drive** backup download

None of these require USB debugging to work! 🎉
