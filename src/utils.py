"""
Utility functions used across the project
Random helper stuff that doesn't fit elsewhere
"""

import hashlib
import json
from datetime import datetime

def calculate_file_hash(filepath):
    """
    Calculate SHA256 hash of a file
    Important for chain of custody in forensics
    """
    sha256_hash = hashlib.sha256()
    
    try:
        with open(filepath, "rb") as f:
            # Read in chunks to handle large files
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except FileNotFoundError:
        return None

def format_timestamp(timestamp_ms):
    """
    Convert millisecond timestamp to readable format
    WhatsApp uses milliseconds since epoch
    """
    try:
        dt = datetime.fromtimestamp(timestamp_ms / 1000)
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    except:
        return "Invalid timestamp"

def sanitize_phone_number(number):
    """
    Clean up phone numbers for display
    Removes WhatsApp suffix and formats nicely
    """
    if '@s.whatsapp.net' in number:
        number = number.replace('@s.whatsapp.net', '')
    
    # Basic formatting - could be improved
    if len(number) == 10:
        return f"({number[:3]}) {number[3:6]}-{number[6:]}"
    return number

def export_to_json(data, filename):
    """
    Export recovered messages to JSON file
    TODO: Add CSV export option
    TODO: Add HTML report generation
    """
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, default=str)
        return True
    except Exception as e:
        print(f"Error exporting to JSON: {e}")
        return False

# Testing
if __name__ == "__main__":
    # Quick tests
    print("Testing utils...")
    
    # Test timestamp conversion
    test_ts = 1698537600000  # Some timestamp
    print(f"Timestamp: {format_timestamp(test_ts)}")
    
    # Test phone formatting
    test_phone = "1234567890@s.whatsapp.net"
    print(f"Phone: {sanitize_phone_number(test_phone)}")
    
    print("Utils working!")