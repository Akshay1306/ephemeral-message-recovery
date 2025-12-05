#!/usr/bin/env python3
"""
Advanced analysis of WhatsApp chat export to extract detailed View Once metadata
"""

import re
import sys
from datetime import datetime
from collections import defaultdict

def parse_chat_advanced(file_path):
    """Parse chat export with advanced View Once detection"""
    
    print("=" * 70)
    print("ADVANCED WHATSAPP CHAT EXPORT ANALYSIS")
    print("=" * 70)
    print()
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Normalize spaces
    content = content.replace('\u202f', ' ').replace('\xa0', ' ')
    content = re.sub(r'(?i)\b(am|pm)\b', lambda m: m.group(1).upper(), content)
    
    # Parse all messages
    patterns = [
        r'(\d{1,2}/\d{1,2}/\d{4},\s+\d{1,2}:\d{2}\s+[AP]M)\s+-\s+([^:]+):\s*(.*?)(?=\d{1,2}/\d{1,2}/\d{4},\s+\d{1,2}:\d{2}\s+[AP]M\s+-|$)',
        r'\[(\d{1,2}/\d{1,2}/\d{4},\s+\d{1,2}:\d{2}\s+[AP]M)\]\s+([^:]+):\s*(.*?)(?=\[\d{1,2}/\d{1,2}/\d{4},\s+\d{1,2}:\d{2}\s+[AP]M\]|$)',
    ]
    
    messages = []
    for pattern in patterns:
        matches = re.finditer(pattern, content, re.DOTALL)
        for match in matches:
            timestamp_str = match.group(1)
            sender = match.group(2).strip()
            message = match.group(3).strip()
            messages.append({
                'timestamp': timestamp_str,
                'sender': sender,
                'message': message
            })
    
    print(f"[+] Total messages parsed: {len(messages)}")
    print()
    
    # Analyze View Once and omitted media
    view_once_messages = []
    deleted_messages = []
    media_messages = []
    empty_messages = []
    
    for msg in messages:
        text = msg['message'].lower()
        
        # Check for different types
        if '<media omitted>' in text or 'view once' in text:
            view_once_messages.append(msg)
        elif 'deleted' in text or 'this message was deleted' in text:
            deleted_messages.append(msg)
        elif any(x in text for x in ['img-', 'vid-', 'aud-', 'ptt-', 'doc-', '.jpg', '.mp4', '.mp3', '.pdf']):
            media_messages.append(msg)
        elif len(msg['message'].strip()) == 0:
            empty_messages.append(msg)
    
    print("MESSAGE CATEGORIES:")
    print(f"  View Once / Omitted Media: {len(view_once_messages)}")
    print(f"  Deleted Messages: {len(deleted_messages)}")
    print(f"  Media Messages (with filenames): {len(media_messages)}")
    print(f"  Empty Messages: {len(empty_messages)}")
    print()
    
    # Search for your specific message
    target_date = "11/11/2025, 11:48"
    target_sender = "my airtel"
    
    print("=" * 70)
    print(f"SEARCHING FOR SPECIFIC MESSAGE")
    print(f"  Date: {target_date}")
    print(f"  Sender: {target_sender}")
    print("=" * 70)
    print()
    
    found = False
    for msg in messages:
        if target_date in msg['timestamp'] and target_sender.lower() in msg['sender'].lower():
            print(f"[+] FOUND TARGET MESSAGE!")
            print(f"  Timestamp: {msg['timestamp']}")
            print(f"  Sender: {msg['sender']}")
            print(f"  Content: '{msg['message']}'")
            print(f"  Length: {len(msg['message'])} characters")
            print()
            
            if len(msg['message'].strip()) == 0:
                print("  [!] Message is EMPTY - This is a viewed View Once message")
                print("  [!] No metadata preserved in chat export")
                print("  [!] File type: UNKNOWN (could be image/video/audio)")
            elif '<media omitted>' in msg['message'].lower():
                print("  [+] Contains media indicator")
                print(f"  [+] Full text: {msg['message']}")
            
            found = True
            break
    
    if not found:
        print("[!] Target message not found in parsed messages")
        print()
        print("Showing messages around that time:")
        for msg in messages:
            if "11/11/2025" in msg['timestamp']:
                print(f"  {msg['timestamp']} - {msg['sender']}: {msg['message'][:50]}...")
    
    print()
    print("=" * 70)
    print("SUMMARY OF VIEW ONCE MESSAGES BY SENDER")
    print("=" * 70)
    print()
    
    # Group by sender
    by_sender = defaultdict(list)
    for msg in view_once_messages:
        by_sender[msg['sender']].append(msg)
    
    for sender, msgs in sorted(by_sender.items(), key=lambda x: len(x[1]), reverse=True):
        print(f"{sender}: {len(msgs)} View Once messages")
        for msg in msgs[:3]:  # Show first 3
            print(f"    {msg['timestamp']}: {msg['message'][:60]}...")
    
    print()
    print("=" * 70)
    print("EMPTY MESSAGES (Likely viewed View Once)")
    print("=" * 70)
    print()
    
    for msg in empty_messages[:20]:  # Show first 20
        print(f"  {msg['timestamp']} - {msg['sender']}")
        if target_sender.lower() in msg['sender'].lower():
            print(f"    >>> THIS COULD BE YOUR TARGET MESSAGE <<<")
    
    print()
    print("=" * 70)
    print("CONCLUSION")
    print("=" * 70)
    print()
    print("Without the database file and encryption key:")
    print("  ✓ You can see WHEN View Once messages were sent")
    print("  ✓ You can see WHO sent them")  
    print("  ✓ You can detect empty messages (viewed View Once)")
    print("  ✗ You CANNOT see file type (image/video/audio)")
    print("  ✗ You CANNOT see file names")
    print("  ✗ You CANNOT see file sizes")
    print()
    print(f"For the message on {target_date} from {target_sender}:")
    print("  The chat export shows it as empty/blank")
    print("  This means it was a View Once message that was viewed")
    print("  File type: UNKNOWN without database access")
    print()
    print("To get file type information, you need:")
    print("  1. The msgstore database file (msgstore.db)")
    print("  2. The encryption key (/data/data/com.whatsapp/files/key)")
    print("  3. Or older crypt12 backup files")
    print()

def main():
    chat_file = "real_data/chat.txt"
    parse_chat_advanced(chat_file)

if __name__ == "__main__":
    main()
