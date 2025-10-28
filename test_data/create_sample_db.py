"""
Create a sample WhatsApp database for testing
This simulates what a real msgstore.db looks like
"""

import sqlite3
import os
from datetime import datetime, timedelta

def create_sample_database():
    """Create a test database that mimics WhatsApp structure"""
    
    db_path = "sample_msgstore.db"
    
    # Remove old database if exists
    if os.path.exists(db_path):
        os.remove(db_path)
        print("[+] Removed old test database")
    
    # Create new database
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create message table (simplified WhatsApp structure)
    cursor.execute("""
        CREATE TABLE message (
            key_id TEXT PRIMARY KEY,
            key_remote_jid TEXT,
            data TEXT,
            timestamp INTEGER,
            media_wa_type INTEGER,
            media_size INTEGER,
            media_url TEXT,
            media_mime_type TEXT
        )
    """)
    
    # Insert sample regular messages
    base_time = int((datetime.now() - timedelta(days=1)).timestamp() * 1000)
    
    sample_messages = [
        ("msg1", "1234567890@s.whatsapp.net", "Hey, how are you?", base_time, 0, 0, None, None),
        ("msg2", "1234567890@s.whatsapp.net", "I'm doing great!", base_time + 60000, 0, 0, None, None),
        ("msg3", "1234567890@s.whatsapp.net", "Check out this photo", base_time + 120000, 1, 45678, "https://example.com/photo.jpg", "image/jpeg"),
    ]
    
    for msg in sample_messages:
        cursor.execute("""
            INSERT INTO message VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, msg)
    
    # Insert View Once messages
    view_once_messages = [
        ("vo1", "9876543210@s.whatsapp.net", "View once photo", base_time + 180000, 7, 123456, "https://example.com/vo1.jpg", "image/jpeg"),
        ("vo2", "9876543210@s.whatsapp.net", "Another view once", base_time + 240000, 7, 0, "https://example.com/vo2.jpg", "image/jpeg"),  # This one was viewed (size = 0)
        ("vo3", "1234567890@s.whatsapp.net", "Secret pic", base_time + 300000, 7, 0, "https://example.com/vo3.jpg", "image/jpeg"),  # Also viewed
    ]
    
    for msg in view_once_messages:
        cursor.execute("""
            INSERT INTO message VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, msg)
    
    conn.commit()
    conn.close()
    
    print(f"[+] Created sample database: {db_path}")
    print(f"[+] Added {len(sample_messages)} regular messages")
    print(f"[+] Added {len(view_once_messages)} View Once messages")
    print(f"[+] 2 View Once messages are marked as 'viewed' (deleted)")
    print()
    print("[!] This simulates real WhatsApp data where:")
    print("    - Viewed messages have media_size = 0")
    print("    - But the database record still exists!")
    print("    - This is what we can recover!")

if __name__ == "__main__":
    create_sample_database()