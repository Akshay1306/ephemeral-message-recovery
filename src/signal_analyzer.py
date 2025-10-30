"""
Signal-specific message recovery
Handles encrypted databases and disappearing messages
"""

import os
import sys
from datetime import datetime
from crypto_utils import SQLCipherHandler

class SignalAnalyzer:
    """
    Specialized analyzer for Signal messenger
    
    Handles:
    - SQLCipher encrypted databases
    - Disappearing message timers
    - Encrypted backup files
    """
    
    def __init__(self, signal_data_path):
        self.data_path = signal_data_path
        self.db_path = os.path.join(signal_data_path, "database", "signal.db")
        self.crypto_handler = None
        self.is_encrypted = False
    
    def check_database(self):
        """Check if Signal database exists and get encryption status"""
        if not os.path.exists(self.db_path):
            print(f"[-] Signal database not found at: {self.db_path}")
            print("[!] Expected location: /data/data/org.thoughtcrime.securesms/databases/")
            return False
        
        print(f"[+] Found Signal database: {self.db_path}")
        
        # Check encryption
        self.crypto_handler = SQLCipherHandler(self.db_path)
        self.is_encrypted = self.crypto_handler.is_encrypted()
        
        if self.is_encrypted:
            print("[!] Database is encrypted with SQLCipher")
            print("[!] Decryption key required for analysis")
            return 'encrypted'
        else:
            print("[+] Database is not encrypted")
            return 'plaintext'
    
    def get_database_info(self):
        """Get metadata about Signal database"""
        if not os.path.exists(self.db_path):
            return None
        
        stats = os.stat(self.db_path)
        
        info = {
            'path': self.db_path,
            'size': stats.st_size,
            'modified': datetime.fromtimestamp(stats.st_mtime),
            'encrypted': self.is_encrypted
        }
        
        # Check for WAL file
        wal_path = self.db_path + "-wal"
        if os.path.exists(wal_path):
            info['wal_exists'] = True
            info['wal_size'] = os.path.getsize(wal_path)
        else:
            info['wal_exists'] = False
        
        return info
    
    def analyze_unencrypted(self):
        """
        Analyze Signal database if not encrypted
        (Rare case - older versions or disabled encryption)
        """
        if self.is_encrypted:
            print("[-] Database is encrypted - use decrypt_and_analyze()")
            return None
        
        import sqlite3
        
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Get table list
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = [row[0] for row in cursor.fetchall()]
            
            print(f"[+] Found {len(tables)} tables in Signal database")
            
            # Look for message table
            if 'sms' in tables:
                cursor.execute("SELECT COUNT(*) FROM sms")
                msg_count = cursor.fetchone()[0]
                print(f"[+] Found {msg_count} messages in sms table")
            
            conn.close()
            return tables
            
        except Exception as e:
            print(f"[-] Error analyzing database: {e}")
            return None
    
    def decrypt_and_analyze(self, key=None, passphrase=None):
        """
        Attempt to decrypt and analyze Signal database
        
        Args:
            key: Encryption key (if extracted)
            passphrase: Backup passphrase (30 digits)
        """
        if not self.is_encrypted:
            print("[!] Database is not encrypted")
            return self.analyze_unencrypted()
        
        print("\n" + "=" * 70)
        print("Signal Database Decryption")
        print("=" * 70)
        print()
        
        if key:
            print("[*] Using provided encryption key...")
            # Would decrypt here
            print("[!] Decryption requires pysqlcipher3 library")
            print("    Install with: pip install pysqlcipher3")
            
        elif passphrase:
            print("[*] Deriving key from passphrase...")
            # Would derive and decrypt
            print("[!] Passphrase-based decryption not yet implemented")
            
        else:
            print("[!] No decryption method provided")
            print("\nAvailable methods:")
            methods = self.crypto_handler.get_decryption_methods()
            for i, method in enumerate(methods, 1):
                print(f"\n  {i}. {method['name']}")
                print(f"     {method['description']}")
        
        return None
    
    def find_disappearing_messages(self):
        """
        Find messages with disappearing message timers
        These are Signal's equivalent to ephemeral messages
        """
        print("[*] Disappearing message analysis")
        print("[!] Requires decrypted database access")
        
        # In real implementation, would query:
        # SELECT * FROM sms WHERE expires_in > 0
        # expires_in field shows timer duration (seconds)
        
        return []
    
    def analyze_attachments(self):
        """Analyze Signal attachment storage"""
        attachments_path = os.path.join(self.data_path, "attachments")
        
        if not os.path.exists(attachments_path):
            print("[-] Attachments directory not found")
            return []
        
        attachments = []
        for root, dirs, files in os.walk(attachments_path):
            for filename in files:
                filepath = os.path.join(root, filename)
                stats = os.stat(filepath)
                
                attachments.append({
                    'filename': filename,
                    'path': filepath,
                    'size': stats.st_size,
                    'modified': datetime.fromtimestamp(stats.st_mtime)
                })
        
        print(f"[+] Found {len(attachments)} attachment files")
        return attachments
    
    def generate_signal_report(self):
        """Generate analysis report for Signal"""
        print("\n" + "=" * 70)
        print("SIGNAL ANALYSIS REPORT")
        print("=" * 70)
        print()
        
        # Database info
        db_info = self.get_database_info()
        if db_info:
            print("Database Information:")
            print(f"  Path: {db_info['path']}")
            print(f"  Size: {db_info['size']:,} bytes")
            print(f"  Modified: {db_info['modified']}")
            print(f"  Encrypted: {db_info['encrypted']}")
            print(f"  WAL file: {db_info['wal_exists']}")
        
        # Attachments
        print("\nAttachment Storage:")
        attachments = self.analyze_attachments()
        if attachments:
            total_size = sum(a['size'] for a in attachments)
            print(f"  Total attachments: {len(attachments)}")
            print(f"  Total size: {total_size:,} bytes")
        
        # Recommendations
        print("\nRecommendations:")
        if self.is_encrypted:
            print("  ⚠ Database is encrypted")
            print("  → Extract encryption key from device (requires root)")
            print("  → Or obtain 30-digit backup passphrase from user")
        else:
            print("  ✓ Database is accessible for analysis")
        
        if db_info and db_info['wal_exists']:
            print("  ✓ WAL file present - may contain additional data")
        
        print("\n" + "=" * 70)


def test_signal_analyzer():
    """Test Signal analyzer"""
    print("=" * 70)
    print("Signal Messenger Analyzer")
    print("=" * 70)
    print()
    
    # Simulate Signal data directory
    test_signal_path = "test_data/signal_data"
    test_db_path = os.path.join(test_signal_path, "database")
    
    os.makedirs(test_db_path, exist_ok=True)
    
    # Create fake encrypted database
    test_db = os.path.join(test_db_path, "signal.db")
    if not os.path.exists(test_db):
        with open(test_db, 'wb') as f:
            # Encrypted database simulation
            f.write(b'\x00\x01\x02\x03' + b'\x00' * 1000)
    
    analyzer = SignalAnalyzer(test_signal_path)
    
    status = analyzer.check_database()
    
    if status == 'encrypted':
        print("\n[!] As expected - Signal uses encryption")
        analyzer.generate_signal_report()
    elif status == 'plaintext':
        print("\n[+] Database is accessible")
        analyzer.analyze_unencrypted()


if __name__ == "__main__":
    test_signal_analyzer()