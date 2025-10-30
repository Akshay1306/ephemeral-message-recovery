"""
SQLite Parser for Ephemeral Message Recovery
Author: [Your Name]
Date: October 2024

This module parses SQLite databases to recover "deleted" messages
from messaging apps like WhatsApp and Signal.
"""

import sqlite3
import os
from datetime import datetime

# NOTE TO SELF: Remember to add proper error handling for corrupted databases
# Also need to think about how to handle really large databases (>1GB)

# FIXME: The timestamp conversion might be off by timezone
# Need to test with actual device data

# Ideas for future:
# - Add GUI using tkinter (make it more user-friendly)
# - Export results to JSON or CSV
# - Add visualization of message timeline
# - Maybe web interface? Flask could work

class EphemeralMessageParser:
    """
    Main parser class for recovering deleted messages from SQLite databases.
    
    Currently supports:
    - WhatsApp msgstore.db
    - Basic deleted record detection
    
    TODO:
    - Add Signal database support
    - Implement WAL file parsing
    - Add encryption handling for Signal
    """
    
    def __init__(self, db_path):
        """Initialize parser with database path"""
        self.db_path = db_path
        self.connection = None
        self.app_type = self._detect_app_type()
        
    def _detect_app_type(self):
        """
        Detect which app this database belongs to based on filename
        
        Returns:
            str: 'whatsapp', 'signal', or 'unknown'
        """
        filename = os.path.basename(self.db_path).lower()
        
        if 'msgstore' in filename or 'whatsapp' in filename:
            return 'whatsapp'
        elif 'signal' in filename:
            return 'signal'
        else:
            return 'unknown'
    
    def connect(self):
        """Open connection to SQLite database"""
        try:
            self.connection = sqlite3.connect(self.db_path)
            print(f"[+] Successfully connected to {self.db_path}")
            print(f"[+] Detected app type: {self.app_type}")
            return True
        except sqlite3.Error as e:
            print(f"[-] Error connecting to database: {e}")
            return False
    
    def get_tables(self):
        """
        Get list of all tables in the database
        
        Returns:
            list: Table names
        """
        if not self.connection:
            print("[-] No database connection")
            return []
        
        cursor = self.connection.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = [row[0] for row in cursor.fetchall()]
        
        print(f"[+] Found {len(tables)} tables")
        return tables
    
    def get_whatsapp_messages(self, limit=50):
        """
        Retrieve recent messages from WhatsApp database
        
        Args:
            limit (int): Number of messages to retrieve
            
        Returns:
            list: List of message dictionaries
        """
        if self.app_type != 'whatsapp':
            print("[-] This is not a WhatsApp database")
            return []
        
        cursor = self.connection.cursor()
        
        # WhatsApp stores messages in 'message' or 'messages' table
        # Trying both because different versions use different names
        try:
            query = """
                SELECT 
                    key_id,
                    key_remote_jid,
                    data,
                    timestamp,
                    media_wa_type,
                    media_size
                FROM message 
                ORDER BY timestamp DESC 
                LIMIT ?
            """
            cursor.execute(query, (limit,))
        except sqlite3.OperationalError:
            # Maybe it's called 'messages' instead
            try:
                query = """
                    SELECT 
                        _id,
                        key_remote_jid,
                        data,
                        timestamp,
                        media_wa_type,
                        media_size
                    FROM messages
                    ORDER BY timestamp DESC 
                    LIMIT ?
                """
                cursor.execute(query, (limit,))
            except sqlite3.OperationalError as e:
                print(f"[-] Could not query messages: {e}")
                return []
        
        messages = []
        for row in cursor.fetchall():
            msg = {
                'id': row[0],
                'chat': row[1],
                'text': row[2],
                'timestamp': row[3],
                'media_type': row[4],
                'media_size': row[5]
            }
            messages.append(msg)
        
        print(f"[+] Retrieved {len(messages)} messages")
        return messages
    
    def find_view_once_messages(self):
        """
        Find WhatsApp View Once messages (including "deleted" ones)
        
        View Once messages have media_wa_type = 7
        When viewed, media_size becomes 0 but record remains!
        
        Returns:
            list: View Once messages with recovery potential
        """
        if self.app_type != 'whatsapp':
            print("[-] View Once is WhatsApp-specific")
            return []
        
        cursor = self.connection.cursor()
        
        # Look for View Once messages (media_wa_type = 7)
        try:
            query = """
                SELECT 
                    key_id,
                    key_remote_jid,
                    data,
                    timestamp,
                    media_size,
                    media_url,
                    media_mime_type
                FROM message
                WHERE media_wa_type = 7
                ORDER BY timestamp DESC
            """
            cursor.execute(query)
            
            view_once_msgs = []
            for row in cursor.fetchall():
                msg = {
                    'id': row[0],
                    'chat': row[1],
                    'caption': row[2],
                    'timestamp': datetime.fromtimestamp(row[3] / 1000),  # Convert from ms
                    'media_size': row[4],
                    'media_url': row[5],
                    'media_type': row[6],
                    'status': 'viewed' if row[4] == 0 else 'not_viewed'
                }
                view_once_msgs.append(msg)
            
            # Debug: Print first few results to see what we're getting
            # (Uncomment when troubleshooting)
            # for msg in view_once_msgs[:3]:
            #     print(f"DEBUG: {msg}")
            
            print(f"[+] Found {len(view_once_msgs)} View Once messages")
            
            # Count how many were already viewed (potentially recoverable)
            viewed_count = sum(1 for m in view_once_msgs if m['status'] == 'viewed')
            print(f"[!] {viewed_count} were already viewed (marked as 'deleted')")
            
            return view_once_msgs
            
        except sqlite3.OperationalError as e:
            print(f"[-] Error querying View Once messages: {e}")
            return []
    
    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
            print("[+] Database connection closed")
    
    # ============================================
    # NEW METHODS - Added for Phase 1 enhancement
    # ============================================
    
    def analyze_with_wal(self):
        """
        Analyze database with WAL file recovery
        
        Returns:
            dict: Combined results from database and WAL
        """
        from wal_parser import WALParser
        
        results = {
            'database_messages': [],
            'wal_messages': [],
            'total_recovered': 0
        }
        
        # Get messages from main database
        results['database_messages'] = self.find_view_once_messages()
        
        # Check for WAL file
        wal_path = self.db_path + "-wal"
        wal_parser = WALParser(wal_path)
        
        if wal_parser.check_wal_file():
            print("\n[+] WAL file found - analyzing...")
            results['wal_messages'] = wal_parser.find_message_patterns()
        else:
            print("\n[!] No WAL file found (normal for older databases)")
        
        results['total_recovered'] = len(results['database_messages']) + len(results['wal_messages'])
        
        return results
    
    def correlate_with_cache(self, cache_path):
        """
        Correlate database findings with cache files
        
        Args:
            cache_path: Path to app cache directory
            
        Returns:
            dict: Correlated results
        """
        from cache_scanner import CacheScanner
        
        print("\n[+] Scanning cache directory...")
        scanner = CacheScanner(cache_path)
        cache_files = scanner.scan_directory()
        vo_thumbnails = scanner.find_view_once_thumbnails(cache_files)
        
        # Get database messages
        db_messages = self.find_view_once_messages()
        
        # Try to correlate
        correlations = []
        for msg in db_messages:
            msg_timestamp = msg['timestamp']
            
            # Look for cache files around the same time
            for cache_file in vo_thumbnails:
                time_diff = abs((cache_file['created'] - msg_timestamp).total_seconds())
                
                # If within 5 minutes, likely related
                if time_diff < 300:
                    correlations.append({
                        'message': msg,
                        'cache_file': cache_file,
                        'confidence': 'high' if time_diff < 60 else 'medium',
                        'time_diff_seconds': time_diff
                    })
        
        print(f"[+] Found {len(correlations)} correlations between DB and cache")
        
        return {
            'database_messages': db_messages,
            'cache_files': vo_thumbnails,
            'correlations': correlations
        }


# Simple test function
def main():
    """Test the parser with a sample database"""
    print("=" * 50)
    print("Ephemeral Message Recovery Tool")
    print("Version 0.1 - WhatsApp Support")
    print("=" * 50)
    print()
    
    # For testing
    test_db = "test_data/sample_msgstore.db"
    
    if not os.path.exists(test_db):
        print(f"[-] Test database not found: {test_db}")
        print("[!] Please place a WhatsApp msgstore.db file in test_data/")
        print("[!] You can extract this from an Android device using ADB")
        return
    
    # Initialize parser
    parser = EphemeralMessageParser(test_db)
    
    # Connect
    if not parser.connect():
        return
    
    # Get tables
    print("\n" + "=" * 50)
    print("STEP 1: Analyzing Database Structure")
    print("=" * 50)
    tables = parser.get_tables()
    print("\nTables found:")
    for table in tables:
        print(f"  - {table}")
    
    # Get recent messages
    print("\n" + "=" * 50)
    print("STEP 2: Retrieving Recent Messages")
    print("=" * 50)
    messages = parser.get_whatsapp_messages(limit=10)
    
    if messages:
        print("\nSample messages:")
        for i, msg in enumerate(messages[:5], 1):
            print(f"\n  Message {i}:")
            print(f"    Chat: {msg['chat']}")
            print(f"    Text: {msg['text'][:50] if msg['text'] else 'N/A'}...")
            print(f"    Type: {msg['media_type']}")
    
    # Find View Once messages
    print("\n" + "=" * 50)
    print("STEP 3: Searching for View Once Messages")
    print("=" * 50)
    view_once = parser.find_view_once_messages()
    
    if view_once:
        print("\nView Once messages found:")
        for i, msg in enumerate(view_once, 1):
            print(f"\n  [{i}] Status: {msg['status'].upper()}")
            print(f"      Time: {msg['timestamp']}")
            print(f"      Chat: {msg['chat']}")
            print(f"      Type: {msg['media_type']}")
            if msg['status'] == 'viewed':
                print(f"      [!] This message was 'deleted' but we found the record!")
    
    parser.close()
    
    print("\n" + "=" * 50)
    print("Analysis Complete")
    print("=" * 50)


if __name__ == "__main__":
    main()