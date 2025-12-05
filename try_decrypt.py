#!/usr/bin/env python3
"""
WhatsApp Crypt14 Decryption Tool
Attempts to decrypt msgstore.db.crypt14 files
"""

import sys
import os
from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
import hashlib

def try_decrypt_without_key(encrypted_file, output_file):
    """Try to decrypt without key (sometimes works for certain backups)"""
    print(f"[*] Attempting to decrypt without key file...")
    print(f"[*] Input: {encrypted_file}")
    
    try:
        with open(encrypted_file, 'rb') as f:
            data = f.read()
        
        # Check if it's actually encrypted
        header = data[:15]
        print(f"[*] File header: {header[:15]}")
        
        # Crypt14 header check
        if data[:2] != b'\x00\x01':
            print("[!] Warning: Unexpected header format")
        
        # Try to extract potential SQLite database after header
        # Crypt14 has 67-byte header
        header_size = 67
        potential_db = data[header_size:]
        
        # Check if it starts with SQLite magic bytes
        if potential_db[:16] == b'SQLite format 3\x00':
            print("[+] Found unencrypted SQLite database!")
            with open(output_file, 'wb') as f:
                f.write(potential_db)
            return True
        
        print("[!] Database appears to be encrypted")
        print("[!] Need the encryption key file")
        return False
        
    except Exception as e:
        print(f"[!] Error: {e}")
        return False

def decrypt_with_key(encrypted_file, key_file, output_file):
    """Decrypt crypt14 with key file"""
    print(f"[*] Attempting to decrypt with key file...")
    print(f"[*] Input: {encrypted_file}")
    print(f"[*] Key: {key_file}")
    
    try:
        # Read the key
        with open(key_file, 'rb') as f:
            key_data = f.read()
        
        print(f"[*] Key size: {len(key_data)} bytes")
        
        # Read encrypted data
        with open(encrypted_file, 'rb') as f:
            encrypted = f.read()
        
        # Crypt14 format:
        # - Header: 67 bytes
        # - IV: 16 bytes  
        # - Encrypted data: rest
        # - Tag: last 16 bytes
        
        header_size = 67
        header = encrypted[:header_size]
        
        print(f"[*] File size: {len(encrypted)} bytes")
        print(f"[*] Header: {header[:20].hex()}")
        
        # Extract IV (after header)
        iv = encrypted[header_size:header_size + 16]
        
        # Extract encrypted data and tag
        encrypted_data = encrypted[header_size + 16:-16]
        tag = encrypted[-16:]
        
        print(f"[*] IV: {iv.hex()[:32]}...")
        print(f"[*] Tag: {tag.hex()}")
        print(f"[*] Encrypted data size: {len(encrypted_data)} bytes")
        
        # Derive encryption key using PBKDF2
        # WhatsApp uses the key file as password
        derived_key = PBKDF2(key_data, b'', dkLen=32, count=1)
        
        # Try AES-GCM decryption
        cipher = AES.new(derived_key, AES.MODE_GCM, nonce=iv)
        
        try:
            decrypted = cipher.decrypt_and_verify(encrypted_data, tag)
            print("[+] Decryption successful!")
            
            # Verify it's SQLite
            if decrypted[:16] == b'SQLite format 3\x00':
                print("[+] Valid SQLite database detected!")
                with open(output_file, 'wb') as f:
                    f.write(decrypted)
                print(f"[+] Decrypted database saved to: {output_file}")
                return True
            else:
                print("[!] Decrypted but not SQLite format")
                print(f"[!] First bytes: {decrypted[:32].hex()}")
                return False
                
        except Exception as e:
            print(f"[!] Decryption failed: {e}")
            return False
            
    except FileNotFoundError as e:
        print(f"[!] File not found: {e}")
        return False
    except Exception as e:
        print(f"[!] Error: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    print("=" * 60)
    print("WhatsApp Crypt14 Decryption Tool")
    print("=" * 60)
    print()
    
    encrypted_file = "real_data/signal_data/database/msgstore.db.crypt14"
    key_file = "real_data/signal_data/database/key"
    output_file = "real_data/signal_data/database/msgstore_decrypted.db"
    
    # Check if encrypted file exists
    if not os.path.exists(encrypted_file):
        print(f"[!] Encrypted file not found: {encrypted_file}")
        return
    
    # Try without key first
    print("[1] Attempting decryption without key...")
    print("-" * 60)
    if try_decrypt_without_key(encrypted_file, output_file):
        print("\n[+] SUCCESS! Database decrypted without key")
        print(f"[+] Output: {output_file}")
        return
    
    print()
    print("[2] Checking for key file...")
    print("-" * 60)
    
    # Check if key file exists
    if not os.path.exists(key_file):
        print(f"[!] Key file not found: {key_file}")
        print()
        print("=" * 60)
        print("NEXT STEPS:")
        print("=" * 60)
        print()
        print("The database is encrypted. You need the 'key' file.")
        print()
        print("Option 1: Get the key from your phone")
        print("  Location: /data/data/com.whatsapp/files/key")
        print("  Note: Requires ROOT access or special file manager")
        print()
        print("Option 2: Use a rooted file manager")
        print("  - Install 'Solid Explorer' + Root addon")
        print("  - Or 'Root Browser' from Play Store")
        print("  - Navigate to /data/data/com.whatsapp/files/")
        print("  - Copy 'key' file to PC")
        print()
        print("Option 3: Extract from Google Drive backup")
        print("  - Use 'WhatsApp-Key-DB-Extractor' tool")
        print("  - https://github.com/YuvrajRaghuvanshiS/WhatsApp-Key-Database-Extractor")
        print()
        print(f"Copy the 'key' file to: {os.path.dirname(key_file)}")
        print("Then run this script again.")
        print()
        return
    
    # Try with key
    if decrypt_with_key(encrypted_file, key_file, output_file):
        print("\n[+] SUCCESS! Database decrypted")
        print(f"[+] Output: {output_file}")
    else:
        print("\n[!] Decryption failed")

if __name__ == "__main__":
    main()
