"""
SQLite WAL (Write-Ahead Log) File Parser
Recovers recently deleted messages from WAL files
"""

import struct
import os

class WALParser:
    """
    Parse SQLite WAL files to recover deleted records
    
    WAL files are transaction logs that persist even after
    messages are deleted from the main database
    """
    
    def __init__(self, wal_path):
        self.wal_path = wal_path
        self.wal_exists = os.path.exists(wal_path)
    
    def check_wal_file(self):
        """Check if WAL file exists and is valid"""
        if not self.wal_exists:
            print("[-] No WAL file found")
            return False
        
        # Check WAL header magic number
        with open(self.wal_path, 'rb') as f:
            magic = f.read(4)
            if magic == b'\x37\x7f\x06\x82' or magic == b'\x37\x7f\x06\x83':
                print("[+] Valid WAL file detected")
                return True
        
        print("[-] Invalid WAL file format")
        return False
    
    def get_wal_size(self):
        """Get size of WAL file"""
        if self.wal_exists:
            size = os.path.getsize(self.wal_path)
            print(f"[+] WAL file size: {size} bytes")
            return size
        return 0
    
    def parse_wal_header(self):
        """
        Parse WAL file header
        
        WAL Header Format (32 bytes):
        - Magic number (4 bytes)
        - File format version (4 bytes)
        - Page size (4 bytes)
        - Checkpoint sequence (4 bytes)
        - Salt-1 (4 bytes)
        - Salt-2 (4 bytes)
        - Checksum-1 (4 bytes)
        - Checksum-2 (4 bytes)
        """
        if not self.check_wal_file():
            return None
        
        with open(self.wal_path, 'rb') as f:
            header_data = f.read(32)
            
            header = {
                'magic': struct.unpack('>I', header_data[0:4])[0],
                'version': struct.unpack('>I', header_data[4:8])[0],
                'page_size': struct.unpack('>I', header_data[8:12])[0],
                'checkpoint': struct.unpack('>I', header_data[12:16])[0],
            }
            
            print(f"[+] WAL page size: {header['page_size']} bytes")
            print(f"[+] WAL version: {header['version']}")
            
            return header
    
    def extract_text_strings(self, min_length=10):
        """
        Extract readable text strings from WAL file
        This is a simple carving method for message recovery
        
        Args:
            min_length: Minimum string length to extract
            
        Returns:
            list: Extracted text strings
        """
        if not self.wal_exists:
            return []
        
        strings = []
        current_string = bytearray()
        
        with open(self.wal_path, 'rb') as f:
            while True:
                byte = f.read(1)
                if not byte:
                    break
                
                # Check if printable ASCII
                if 32 <= byte[0] <= 126:
                    current_string.append(byte[0])
                else:
                    if len(current_string) >= min_length:
                        text = current_string.decode('ascii', errors='ignore')
                        # Filter out common SQLite artifacts
                        if not text.startswith('sqlite_') and not all(c in '0123456789' for c in text):
                            strings.append(text)
                    current_string = bytearray()
        
        print(f"[+] Extracted {len(strings)} text strings from WAL")
        return strings
    
    def find_message_patterns(self):
        """
        Look for WhatsApp message patterns in WAL file
        
        Returns:
            list: Potential deleted messages
        """
        strings = self.extract_text_strings(min_length=5)
        
        messages = []
        phone_pattern = '@s.whatsapp.net'
        
        for s in strings:
            if phone_pattern in s:
                messages.append({
                    'type': 'phone_identifier',
                    'content': s,
                    'source': 'WAL'
                })
            elif len(s) > 20 and ' ' in s:
                # Likely message text
                messages.append({
                    'type': 'message_text',
                    'content': s,
                    'source': 'WAL'
                })
        
        print(f"[+] Found {len(messages)} potential messages in WAL")
        return messages


def test_wal_parser():
    """Test WAL parser with sample database"""
    print("=" * 60)
    print("WAL File Parser Test")
    print("=" * 60)
    print()
    
    db_path = "test_data/sample_msgstore.db"
    wal_path = db_path + "-wal"
    
    # Note: Real WAL files are created automatically by SQLite
    # For testing, we'll just check if one exists
    
    parser = WALParser(wal_path)
    
    if parser.check_wal_file():
        parser.parse_wal_header()
        messages = parser.find_message_patterns()
        
        if messages:
            print("\nRecovered from WAL:")
            for i, msg in enumerate(messages[:5], 1):
                print(f"\n  [{i}] Type: {msg['type']}")
                print(f"      Content: {msg['content'][:50]}...")
    else:
        print("[!] No WAL file present")
        print("[!] WAL files are created when database is actively written to")
        print("[!] In real forensics, you'd often find these on devices")


if __name__ == "__main__":
    test_wal_parser()