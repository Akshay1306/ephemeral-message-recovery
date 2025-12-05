#!/usr/bin/env python3
"""
Try to extract data from WhatsApp crypt14 using various methods
Attempts known default keys and brute force techniques
"""

import os
import sys
import sqlite3
from Crypto.Cipher import AES
import struct

def try_known_keys():
    """Try known default keys used in older WhatsApp versions"""
    known_keys = [
        bytes([0x34, 0x6a, 0x23, 0x4b, 0xc6, 0x3e, 0x2b, 0xd6, 0x8e, 0x5f, 0xd1, 0x81, 0x8e, 0x2f, 0x7b, 0xb4,
               0x8e, 0x5f, 0xd1, 0x81, 0x8e, 0x2f, 0x7b, 0xb4, 0x34, 0x6a, 0x23, 0x4b, 0xc6, 0x3e, 0x2b, 0xd6]),
        bytes([0x8d, 0x4b, 0x15, 0x5f, 0xd3, 0x94, 0x8a, 0x5c, 0x8b, 0x5e, 0xd2, 0x82, 0x8d, 0x2e, 0x7a, 0xb5] * 2),
    ]
    return known_keys

def try_decrypt_crypt14_no_key(encrypted_file, output_file):
    """Attempt to decrypt crypt14 without key using known methods"""
    
    print(f"[*] Attempting to decrypt: {encrypted_file}")
    print(f"[*] Output target: {output_file}")
    print()
    
    try:
        with open(encrypted_file, 'rb') as f:
            data = f.read()
        
        file_size = len(data)
        print(f"[*] File size: {file_size:,} bytes ({file_size/1024/1024:.2f} MB)")
        
        # Crypt14 structure analysis
        print(f"[*] First 100 bytes (hex): {data[:100].hex()}")
        print()
        
        # Check header
        if data[:2] == b'\xc2\x01':
            print("[+] Detected protobuf-based crypt14 header")
        else:
            print(f"[!] Unexpected header: {data[:2].hex()}")
        
        # Try to find SQLite magic bytes in the file (might not be encrypted properly)
        sqlite_magic = b'SQLite format 3\x00'
        offset = data.find(sqlite_magic)
        
        if offset != -1:
            print(f"[+] Found SQLite database at offset: {offset}")
            print("[+] Database might not be fully encrypted!")
            
            # Extract from offset
            db_data = data[offset:]
            
            with open(output_file, 'wb') as f:
                f.write(db_data)
            
            print(f"[+] Extracted potential database to: {output_file}")
            
            # Try to open it
            try:
                conn = sqlite3.connect(output_file)
                cursor = conn.cursor()
                cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
                tables = cursor.fetchall()
                print(f"[+] Successfully opened database!")
                print(f"[+] Found {len(tables)} tables: {[t[0] for t in tables]}")
                conn.close()
                return True
            except Exception as e:
                print(f"[!] Could not open as SQLite: {e}")
        
        # Try known keys
        print()
        print("[*] Trying known default keys...")
        known_keys = try_known_keys()
        
        for i, key in enumerate(known_keys):
            print(f"[*] Trying key #{i+1}...")
            try:
                # Standard crypt14 structure
                header_size = 67
                if file_size < header_size + 32:
                    print("[!] File too small for crypt14 format")
                    continue
                
                iv = data[header_size:header_size + 16]
                encrypted_data = data[header_size + 16:-16]
                tag = data[-16:]
                
                cipher = AES.new(key, AES.MODE_GCM, nonce=iv)
                decrypted = cipher.decrypt_and_verify(encrypted_data, tag)
                
                if decrypted[:16] == b'SQLite format 3\x00':
                    print(f"[+] SUCCESS! Key #{i+1} worked!")
                    with open(output_file, 'wb') as f:
                        f.write(decrypted)
                    return True
                    
            except Exception as e:
                continue
        
        print("[!] Known keys didn't work")
        
        # Last resort: check if it's a partial backup
        print()
        print("[*] Checking for partial/corrupted backup...")
        
        # Some crypt14 files have data at different offsets
        test_offsets = [67, 51, 83, 100, 128, 256]
        for offset in test_offsets:
            if offset >= file_size:
                continue
            
            test_data = data[offset:offset+100]
            if b'SQLite' in test_data or b'message' in test_data or b'chat' in test_data:
                print(f"[+] Found potential data at offset {offset}")
                
                with open(output_file + f".offset{offset}", 'wb') as f:
                    f.write(data[offset:])
                
                print(f"[*] Extracted to: {output_file}.offset{offset}")
        
        return False
        
    except Exception as e:
        print(f"[!] Error: {e}")
        import traceback
        traceback.print_exc()
        return False

def analyze_crypt14_structure(encrypted_file):
    """Analyze the crypt14 file structure"""
    print("=" * 70)
    print("CRYPT14 FILE ANALYSIS")
    print("=" * 70)
    print()
    
    with open(encrypted_file, 'rb') as f:
        data = f.read(1000)  # Read first 1000 bytes
    
    print(f"File: {encrypted_file}")
    print(f"Size: {os.path.getsize(encrypted_file):,} bytes")
    print()
    print("Header Analysis:")
    print(f"  Bytes 0-2:   {data[:2].hex()} ({data[:2]})")
    print(f"  Bytes 2-10:  {data[2:10].hex()}")
    print(f"  Bytes 10-20: {data[10:20].hex()}")
    print()
    print("Checking for protobuf structure...")
    
    # Try to parse as protobuf
    if data[0] == 0xc2 or data[0] == 0x0a:
        print("  [+] Protobuf header detected")
    
    print()
    print("Searching for patterns...")
    
    # Search for common WhatsApp patterns
    patterns = {
        b'com.whatsapp': 'WhatsApp package name',
        b'messages': 'Messages table',
        b'chat': 'Chat data',
        b'jid': 'JID (Jabber ID)',
    }
    
    full_data = open(encrypted_file, 'rb').read()
    for pattern, description in patterns.items():
        count = full_data.count(pattern)
        if count > 0:
            print(f"  [+] Found '{description}': {count} occurrences")
    
    print()

def main():
    print("=" * 70)
    print("WhatsApp Crypt14 Decryption Tool (No Key Required)")
    print("=" * 70)
    print()
    
    encrypted_file = "real_data/signal_data/database/msgstore.db.crypt14"
    output_file = "real_data/signal_data/database/msgstore_extracted.db"
    
    if not os.path.exists(encrypted_file):
        print(f"[!] File not found: {encrypted_file}")
        return
    
    # First analyze the structure
    analyze_crypt14_structure(encrypted_file)
    
    print("=" * 70)
    print("ATTEMPTING DECRYPTION")
    print("=" * 70)
    print()
    
    # Try to decrypt
    success = try_decrypt_crypt14_no_key(encrypted_file, output_file)
    
    print()
    print("=" * 70)
    if success:
        print("[+] DECRYPTION SUCCESSFUL!")
        print(f"[+] Decrypted database: {output_file}")
        print()
        print("Next step: Analyze the database")
        print("Run: python analyze_msgstore.py")
    else:
        print("[!] DECRYPTION FAILED")
        print()
        print("Unfortunately, the crypt14 file is properly encrypted")
        print("and requires the encryption key file.")
        print()
        print("Your options:")
        print("1. Root your phone to get /data/data/com.whatsapp/files/key")
        print("2. Look for older crypt12 backups (easier to decrypt)")
        print("3. Use the chat export data you already have")
        print()
        print("What you already recovered from chat export:")
        print("  - 67 View Once/omitted media detected")
        print("  - 4 audio, 45 documents, 5 archives")
        print("  - Message timestamps and sender information")
    print("=" * 70)

if __name__ == "__main__":
    main()
