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
    
    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
            print("[+] Database connection closed")


# Simple test function
def main():
    """Test the parser with a sample database"""
    print("=" * 50)
    print("Ephemeral Message Recovery Tool")
    print("=" * 50)
    print()
    
    # For testing - you'll replace this with actual database path
    test_db = "../test_data/sample_msgstore.db"
    
    if not os.path.exists(test_db):
        print(f"[-] Test database not found: {test_db}")
        print("[!] Please place a WhatsApp msgstore.db file in test_data/")
        return
    
    # Initialize parser
    parser = EphemeralMessageParser(test_db)
    
    # Connect and get basic info
    if parser.connect():
        tables = parser.get_tables()
        print("\nTables found:")
        for table in tables:
            print(f"  - {table}")
        
        parser.close()


if __name__ == "__main__":
    main()