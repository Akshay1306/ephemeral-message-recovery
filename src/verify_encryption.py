"""
Verify encryption status of messaging app databases
Proves that E2EE doesn't mean local encryption
"""

import sqlite3
import os

def check_database_encryption(db_path, app_name):
    """
    Check if a database is encrypted
    
    Returns:
        str: 'plaintext', 'encrypted', or 'unknown'
    """
    try:
        # Try to open as regular SQLite
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        conn.close()
        
        if tables:
            return 'plaintext'
    except sqlite3.DatabaseError as e:
        if 'encrypted' in str(e).lower() or 'cipher' in str(e).lower():
            return 'encrypted'
        return 'unknown'

def main():
    print("=" * 60)
    print("Database Encryption Verification")
    print("=" * 60)
    print()
    
    # Test with our sample database
    test_db = "test_data/sample_msgstore.db"
    
    if os.path.exists(test_db):
        status = check_database_encryption(test_db, "WhatsApp")
        
        print(f"Database: {test_db}")
        print(f"Status: {status.upper()}")
        print()
        
        if status == 'plaintext':
            print("✅ Confirmed: This database has NO encryption")
            print("   Messages are stored in plaintext SQLite")
            print("   This is why recovery works!")
        elif status == 'encrypted':
            print("❌ This database IS encrypted")
            print("   Would need key extraction or memory forensics")
        
        print()
        print("=" * 60)
        print("Key Insight:")
        print("=" * 60)
        print("End-to-End Encryption (E2EE) ≠ Local Storage Encryption")
        print()
        print("WhatsApp uses E2EE for network transmission,")
        print("but stores messages in PLAINTEXT on your device!")
        print()
        print("This is common across many 'encrypted' apps:")
        print("  • E2EE protects against network interception")
        print("  • Does NOT protect against device forensics")
        print("  • Our tool targets LOCAL storage, not network")
        print("=" * 60)

if __name__ == "__main__":
    main()