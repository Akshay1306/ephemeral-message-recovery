"""
Create realistic-looking WhatsApp database for impressive demo
"""

import sqlite3
import os
from datetime import datetime, timedelta
import random

def create_realistic_database():
    """Create a database with realistic data"""
    
    db_path = "realistic_msgstore.db"
    
    # Remove old one
    if os.path.exists(db_path):
        os.remove(db_path)
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create message table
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
    
    # Base timestamp (7 days ago)
    base_time = int((datetime.now() - timedelta(days=7)).timestamp() * 1000)
    
    # Contact list (realistic names)
    contacts = [
        ("9876543210@s.whatsapp.net", "Friend 1"),
        ("9876543211@s.whatsapp.net", "Family Member"),
        ("9876543212@s.whatsapp.net", "Colleague"),
        ("9876543213@s.whatsapp.net", "Group Chat"),
    ]
    
    # Sample messages
    message_texts = [
        "Hey, how are you doing?",
        "Did you see that meeting today?",
        "Can we schedule a call tomorrow?",
        "Thanks for your help!",
        "Let me know when you're free",
        "Great work on the project!",
        "See you tomorrow",
        "Check this out",
        "Important update",
        "Quick question",
    ]
    
    print("Creating realistic database...")
    print(f"Adding messages over 7 day period...")
    
    msg_id = 1000
    
    # Add regular messages (spread over 7 days)
    for day in range(7):
        for hour in [9, 12, 15, 18, 21]:  # 5 messages per day
            contact = random.choice(contacts)
            text = random.choice(message_texts)
            
            timestamp = base_time + (day * 86400000) + (hour * 3600000)
            
            cursor.execute("""
                INSERT INTO message VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                f"msg_{msg_id}",
                contact[0],
                text,
                timestamp,
                0,  # Regular text message
                0,
                None,
                None
            ))
            msg_id += 1
    
    # Add regular photo messages
    for day in range(7):
        if random.random() > 0.6:  # 40% chance per day
            contact = random.choice(contacts)
            timestamp = base_time + (day * 86400000) + (random.randint(10, 20) * 3600000)
            
            cursor.execute("""
                INSERT INTO message VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                f"msg_{msg_id}",
                contact[0],
                "Photo",
                timestamp,
                1,  # Image
                random.randint(50000, 500000),
                f"https://example.com/media/{msg_id}.jpg",
                "image/jpeg"
            ))
            msg_id += 1
    
    # Add View Once messages (the interesting ones!)
    view_once_scenarios = [
        {
            'contact': "9876543210@s.whatsapp.net",
            'caption': "Check out this photo!",
            'day': 6,
            'hour': 14,
            'viewed': False  # Not yet viewed
        },
        {
            'contact': "9876543211@s.whatsapp.net",
            'caption': "Important document",
            'day': 5,
            'hour': 16,
            'viewed': True  # Already viewed - RECOVERABLE!
        },
        {
            'contact': "9876543212@s.whatsapp.net",
            'caption': "Secret message ;)",
            'day': 4,
            'hour': 20,
            'viewed': True  # Already viewed - RECOVERABLE!
        },
        {
            'contact': "9876543210@s.whatsapp.net",
            'caption': "Private photo",
            'day': 3,
            'hour': 22,
            'viewed': True  # Already viewed - RECOVERABLE!
        },
        {
            'contact': "9876543213@s.whatsapp.net",
            'caption': "View this quickly",
            'day': 2,
            'hour': 11,
            'viewed': True  # Already viewed - RECOVERABLE!
        },
        {
            'contact': "9876543211@s.whatsapp.net",
            'caption': "",
            'day': 1,
            'hour': 19,
            'viewed': False  # Not viewed yet
        },
    ]
    
    print(f"\nAdding View Once messages:")
    for scenario in view_once_scenarios:
        timestamp = base_time + (scenario['day'] * 86400000) + (scenario['hour'] * 3600000)
        
        # If viewed, media_size = 0 (deleted)
        media_size = 0 if scenario['viewed'] else random.randint(100000, 300000)
        
        cursor.execute("""
            INSERT INTO message VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            f"vo_{msg_id}",
            scenario['contact'],
            scenario['caption'],
            timestamp,
            7,  # View Once type
            media_size,
            f"https://example.com/viewonce/{msg_id}.jpg",
            "image/jpeg"
        ))
        
        status = "VIEWED (Recoverable!)" if scenario['viewed'] else "Not viewed yet"
        print(f"  • {scenario['caption'][:30]:30} - {status}")
        
        msg_id += 1
    
    conn.commit()
    conn.close()
    
    # Stats
    total_messages = msg_id - 1000
    viewed_vo = sum(1 for s in view_once_scenarios if s['viewed'])
    
    print(f"\n✅ Database created successfully!")
    print(f"\n📊 Statistics:")
    print(f"   Total messages: {total_messages}")
    print(f"   View Once messages: {len(view_once_scenarios)}")
    print(f"   Recoverable (viewed): {viewed_vo}")
    print(f"   Not yet viewed: {len(view_once_scenarios) - viewed_vo}")
    print(f"\n💾 Saved as: {db_path}")
    print(f"\n🎯 This database will give you an impressive demo!")

if __name__ == "__main__":
    create_realistic_database()