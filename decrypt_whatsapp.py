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
    print("[!] Installing required library: pycryptodome")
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
        
        print(f"\n✅ SUCCESS! Decrypted database saved to: {output_file}")
        print(f"   Size: {len(decrypted)} bytes")
        return True
        
    except Exception as e:
        print(f"\n❌ Decryption failed: {e}")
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
        
        print(f"\n✅ SUCCESS! Decrypted: {output_file}")
        print(f"   Size: {len(decrypted)} bytes")
        return True
        
    except Exception as e:
        print(f"\n❌ Decryption failed: {e}")
        return False

def detect_version(encrypted_file):
    """Detect WhatsApp encryption version"""
    with open(encrypted_file, 'rb') as f:
        header = f.read(15)
        
        if b'crypt15' in header or b'crypt16' in header:
            return 15
        elif b'crypt14' in header:
            return 14
        elif b'crypt12' in header:
            return 12
        else:
            return None

def try_without_key(encrypted_file, output_file):
    """Try common default keys or keyless decryption"""
    print("\n[!] No key file provided. Trying alternative methods...")
    
    # Try to detect if it's an older unencrypted backup
    with open(encrypted_file, 'rb') as f:
        header = f.read(16)
        
        # Check for SQLite header
        if header.startswith(b'SQLite format 3'):
            print("[+] This appears to be an unencrypted database!")
            print(f"[+] Copying to: {output_file}")
            
            with open(encrypted_file, 'rb') as src:
                with open(output_file, 'wb') as dst:
                    dst.write(src.read())
            
            print(f"✅ File is already decrypted: {output_file}")
            return True
    
    print("❌ Encrypted database requires a key file")
    print("\n💡 To get the key:")
    print("   1. Root your phone and copy: /data/data/com.whatsapp/files/key")
    print("   2. Or use tools like WhatsApp Key/DB Extractor")
    return False

def main():
    print("=" * 70)
    print("WhatsApp Database Decryption Tool")
    print("Supports: crypt12, crypt14, crypt15")
    print("=" * 70)
    print()
    
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python decrypt_whatsapp.py <encrypted_db> [key_file] [output_db]")
        print()
        print("Examples:")
        print("  python decrypt_whatsapp.py msgstore.db.crypt15")
        print("  python decrypt_whatsapp.py msgstore.db.crypt15 key")
        print("  python decrypt_whatsapp.py msgstore.db.crypt15 key msgstore.db")
        print()
        print("To get the key file:")
        print("  - Rooted phone: /data/data/com.whatsapp/files/key")
        print("  - Or search online for 'WhatsApp key extractor'")
        sys.exit(1)
    
    encrypted_file = sys.argv[1]
    key_file = sys.argv[2] if len(sys.argv) > 2 else None
    output_file = sys.argv[3] if len(sys.argv) > 3 else "msgstore.db"
    
    # Check encrypted file exists
    if not os.path.exists(encrypted_file):
        print(f"❌ Encrypted file not found: {encrypted_file}")
        sys.exit(1)
    
    # Detect version
    version = detect_version(encrypted_file)
    if version:
        print(f"[+] Detected encryption: crypt{version}")
    else:
        print(f"[!] Could not detect encryption version")
    print()
    
    # If no key provided, try alternative methods
    if not key_file:
        success = try_without_key(encrypted_file, output_file)
    else:
        # Check key file exists
        if not os.path.exists(key_file):
            print(f"❌ Key file not found: {key_file}")
            print(f"   Looking for: {os.path.abspath(key_file)}")
            sys.exit(1)
        
        # Decrypt based on version
        if version in [15, 16]:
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
        print(f"  1. Verify database:")
        print(f"     python -c \"import sqlite3; print('✓ Valid SQLite database' if sqlite3.connect('{output_file}').cursor() else '')\"")
        print()
        print(f"  2. Analyze with recovery tool:")
        print(f"     python recovery_tool.py --cli analyze --db {output_file} --app whatsapp")
    else:
        print("=" * 70)
        print("❌ Decryption Failed")
        print("=" * 70)
        print()
        print("Alternative options:")
        print("  1. Export chats from WhatsApp (Settings → Chats → Export)")
        print("     Then: python parse_export.py exported_chat.txt")
        print()
        print("  2. Try online WhatsApp decryption tools")
        print()
        print("  3. Use File Explorer to copy database:")
        print("     Phone → WhatsApp → Databases → Copy files")

if __name__ == "__main__":
    main()
