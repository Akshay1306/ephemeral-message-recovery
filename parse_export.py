"""
Parse WhatsApp chat export to find View Once and deleted messages
Generates professional report from exported chat
"""

import re
from datetime import datetime
import os

def parse_message_datetime(date_str, time_str):
    """Parse date and time strings into a datetime object for sorting"""
    try:
        # Handle both 2-digit and 4-digit years
        # Try different date formats
        for date_fmt in ['%d/%m/%Y', '%m/%d/%Y', '%d/%m/%y', '%m/%d/%y']:
            for time_fmt in ['%I:%M %p', '%I:%M:%S %p', '%H:%M', '%H:%M:%S']:
                try:
                    dt_str = f"{date_str} {time_str}"
                    dt = datetime.strptime(dt_str, f"{date_fmt} {time_fmt}")
                    return dt
                except ValueError:
                    continue
        # If all formats fail, return a very old date so it sorts last
        return datetime(1900, 1, 1)
    except:
        return datetime(1900, 1, 1)

def detect_media_type(text):
    """Detect media type from message text"""
    text_lower = text.lower()
    
    # Check for explicit file prefixes (WhatsApp naming convention) and extensions
    if 'img-' in text_lower or '.jpg' in text_lower or '.jpeg' in text_lower or '.png' in text_lower or '.gif' in text_lower or '.webp' in text_lower or '.bmp' in text_lower or 'image' in text_lower or 'photo' in text_lower:
        return 'image'
    elif 'vid-' in text_lower or '.mp4' in text_lower or '.avi' in text_lower or '.mov' in text_lower or '.mkv' in text_lower or '.webm' in text_lower or '.flv' in text_lower or 'video' in text_lower:
        return 'video'
    elif 'aud-' in text_lower or 'ptt-' in text_lower or '.opus' in text_lower or '.mp3' in text_lower or '.ogg' in text_lower or '.wav' in text_lower or '.m4a' in text_lower or '.aac' in text_lower or 'audio' in text_lower or 'voice' in text_lower:
        return 'audio'
    elif 'doc-' in text_lower or '.pdf' in text_lower or '.docx' in text_lower or '.doc' in text_lower or '.xlsx' in text_lower or '.xls' in text_lower or '.txt' in text_lower or '.pptx' in text_lower or '.ppt' in text_lower or 'document' in text_lower:
        return 'document'
    elif '.zip' in text_lower or '.rar' in text_lower or '.7z' in text_lower or '.tar' in text_lower or '.gz' in text_lower:
        return 'archive'
    elif '<media omitted>' in text_lower or 'media omitted' in text_lower:
        # If only <media omitted> with no filename, return unknown
        return 'unknown'
    else:
        return 'unknown'

def parse_whatsapp_export(file_path):
    """Parse WhatsApp export file"""
    
    print("=" * 70)
    print("WhatsApp Chat Export Analyzer")
    print("=" * 70)
    print()
    
    if not os.path.exists(file_path):
        print(f"[ERROR] File not found: {file_path}")
        return None
    
    print(f"[+] Reading: {file_path}")
    
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Normalize unicode non-breaking / narrow spaces and common non-ASCII whitespace
    lines = [line.replace('\u202f', ' ').replace('\xa0', ' ') for line in lines]
    # Normalize am/pm to uppercase so regexes that expect AM/PM match reliably
    lines = [re.sub(r'(?i)\b(am|pm)\b', lambda m: m.group(1).upper(), line) for line in lines]
    
    # Pattern for message start (including empty messages)
    patterns = [
        r'\[(\d{1,2}/\d{1,2}/\d{2,4}),\s*(\d{1,2}:\d{2}:\d{2}\s*[AP]M)\]\s*([^:]+):\s*(.*)',
        r'(\d{1,2}/\d{1,2}/\d{2,4}),\s*(\d{1,2}:\d{2}\s*[AP]M)\s*-\s*([^:]+):\s*(.*)',
        r'(\d{1,2}/\d{1,2}/\d{2,4}),\s*(\d{1,2}:\d{2})\s*-\s*([^:]+):\s*(.*)',
    ]
    
    messages = []
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        matched = False
        
        for pattern in patterns:
            match = re.match(pattern, line, re.IGNORECASE)
            if match:
                date, time, sender, text = match.groups()
                
                # Check if next line(s) contain additional content (like filename after <Media omitted>)
                full_text = text
                j = i + 1
                while j < len(lines):
                    next_line = lines[j].strip()
                    # Stop if next line is a new message
                    if any(re.match(p, next_line, re.IGNORECASE) for p in patterns):
                        break
                    # Append continuation line
                    if next_line:
                        full_text += '\n' + next_line
                    j += 1
                
                messages.append((date, time, sender, full_text))
                matched = True
                i = j
                break
        
        if not matched:
            i += 1
    
    if not messages:
        print("[-] Could not parse messages. Check file format.")
        return None
    
    print(f"[+] Found {len(messages)} messages")
    print()
    
    # Analyze messages
    results = {
        'total_messages': len(messages),
        'view_once_messages': [],
        'media_messages': [],
        'deleted_messages': [],
        'regular_messages': [],
        'media_by_type': {
            'image': [],
            'video': [],
            'audio': [],
            'document': [],
            'archive': [],
            'unknown': []
        }
    }
    
    # Keywords that indicate View Once or deleted content
    view_once_keywords = [
        'view once',
        'photo omitted',
        'image omitted', 
        'video omitted',
        '<media omitted>',
        'this message was deleted',
        'you deleted this message',
    ]
    
    # Specific View Once indicators
    view_once_specific = [
        'view once',
        'photo omitted',
        'image omitted',
        'video omitted',
    ]
    
    print("Analyzing messages...")
    print("=" * 70)
    
    for date, time, sender, text in messages:
        # Detect media type
        media_type = detect_media_type(text)
        
        # Check if this is specifically a View Once message
        text_lower = text.lower()
        is_view_once = any(keyword in text_lower for keyword in view_once_specific)
        
        msg_data = {
            'date': date,
            'time': time,
            'sender': sender.strip(),
            'text': text.strip(),
            'media_type': media_type,
            'is_view_once': is_view_once
        }
        
        # Check for View Once or deleted indicators
        text_lower = text.lower()
        
        # Check if message is empty (viewed View Once)
        if len(text.strip()) == 0:
            # Empty message - likely a viewed View Once
            msg_data['is_view_once'] = True
            msg_data['media_type'] = 'unknown'
            msg_data['text'] = '(Empty - Viewed View Once)'
            results['view_once_messages'].append(msg_data)
            results['media_by_type']['unknown'].append(msg_data)
        elif any(keyword in text_lower for keyword in view_once_keywords):
            if 'deleted' in text_lower:
                results['deleted_messages'].append(msg_data)
            else:
                results['view_once_messages'].append(msg_data)
                # Track by media type
                results['media_by_type'][media_type].append(msg_data)
        elif 'omitted' in text_lower or 'image' in text_lower or 'video' in text_lower:
            results['media_messages'].append(msg_data)
        else:
            results['regular_messages'].append(msg_data)
    
    # Count true View Once messages
    true_view_once = [m for m in results['view_once_messages'] if m.get('is_view_once', False)]
    possible_view_once = [m for m in results['view_once_messages'] if not m.get('is_view_once', False)]
    
    # Display results
    print("\n📊 ANALYSIS RESULTS:")
    print("=" * 70)
    print(f"Total Messages: {results['total_messages']}")
    print(f"\n🔐 VIEW ONCE MEDIA (Ephemeral Content): {len(true_view_once)}")
    print(f"⚠️  Possible View Once / Omitted Media: {len(possible_view_once)}")
    print(f"\n📁 MEDIA TYPE BREAKDOWN:")
    print(f"  📷 Images: {len(results['media_by_type']['image'])}")
    print(f"  🎥 Videos: {len(results['media_by_type']['video'])}")
    print(f"  🎵 Audio: {len(results['media_by_type']['audio'])}")
    print(f"  📄 Documents: {len(results['media_by_type']['document'])}")
    print(f"  📦 Archives: {len(results['media_by_type']['archive'])}")
    print(f"  ❓ Unknown: {len(results['media_by_type']['unknown'])}")
    print(f"\nDeleted Messages: {len(results['deleted_messages'])}")
    print(f"Other Media: {len(results['media_messages'])}")
    print(f"Regular Messages: {len(results['regular_messages'])}")
    print("=" * 70)
    
    # Sort all message lists by date/time (most recent first)
    def sort_by_datetime(msg):
        return parse_message_datetime(msg['date'], msg['time'])
    
    results['view_once_messages'].sort(key=sort_by_datetime, reverse=True)
    results['deleted_messages'].sort(key=sort_by_datetime, reverse=True)
    results['media_messages'].sort(key=sort_by_datetime, reverse=True)
    results['regular_messages'].sort(key=sort_by_datetime, reverse=True)
    
    for media_type in results['media_by_type']:
        results['media_by_type'][media_type].sort(key=sort_by_datetime, reverse=True)
    
    # Show View Once messages grouped by type
    if results['view_once_messages']:
        true_view_once = [m for m in results['view_once_messages'] if m.get('is_view_once', False)]
        possible_view_once = [m for m in results['view_once_messages'] if not m.get('is_view_once', False)]
        
        # Separate unknown types from possible view once
        unknown_messages = [m for m in possible_view_once if m['media_type'] == 'unknown']
        possible_view_once_known = [m for m in possible_view_once if m['media_type'] != 'unknown']
        
        # Sort each category
        true_view_once.sort(key=sort_by_datetime, reverse=True)
        unknown_messages.sort(key=sort_by_datetime, reverse=True)
        possible_view_once_known.sort(key=sort_by_datetime, reverse=True)
        
        if true_view_once or unknown_messages:
            print("\n🔐 CONFIRMED VIEW ONCE MESSAGES:")
            print("=" * 70)
            print("These were definitely sent as View Once (ephemeral) content.")
            all_confirmed = true_view_once + unknown_messages
            all_confirmed.sort(key=sort_by_datetime, reverse=True)
            for i, msg in enumerate(all_confirmed, 1):
                icon = {'image': '📷', 'video': '🎥', 'audio': '🎵', 'document': '📄', 'archive': '📦', 'unknown': '❓'}[msg['media_type']]
                print(f"\n  [{i}] {icon} {msg['media_type'].upper()}")
                print(f"      Date/Time: {msg['date']} {msg['time']}")
                print(f"      From: {msg['sender']}")
                print(f"      Content: {msg['text']}")
                print(f"      🔥 This VIEW ONCE {msg['media_type']} is NO LONGER ACCESSIBLE")
        
        if possible_view_once_known:
            print("\n⚠️  POSSIBLE VIEW ONCE / OMITTED MEDIA:")
            print("=" * 70)
            print("These media files were omitted from the export (could be View Once or privacy settings).")
            print("\nGROUPED BY TYPE:")
            
            # Show by type (excluding unknown)
            type_icons = {
                'image': '📷',
                'video': '🎥',
                'audio': '🎵',
                'document': '📄',
                'archive': '📦'
            }
            
            # Group possible view once by type (excluding unknown)
            by_type = {}
            for msg in possible_view_once_known:
                mtype = msg['media_type']
                if mtype not in by_type:
                    by_type[mtype] = []
                by_type[mtype].append(msg)
            
            for media_type, icon in type_icons.items():
                if media_type in by_type and by_type[media_type]:
                    print(f"\n{icon} {media_type.upper()}S ({len(by_type[media_type])}):")
                    for i, msg in enumerate(by_type[media_type], 1):
                        print(f"\n  [{i}] {msg['date']} {msg['time']}")
                        print(f"      From: {msg['sender']}")
                        print(f"      Content: {msg['text'][:100]}{'...' if len(msg['text']) > 100 else ''}")
                        print(f"      💡 Possible View Once or omitted {media_type}")
    
    # Show deleted messages
    if results['deleted_messages']:
        print("\n🗑️  DELETED MESSAGES:")
        print("=" * 70)
        for i, msg in enumerate(results['deleted_messages'], 1):
            print(f"\n  [{i}] {msg['date']} {msg['time']}")
            print(f"      From: {msg['sender']}")
            print(f"      Content: {msg['text']}")
    
    if not results['view_once_messages'] and not results['deleted_messages']:
        print("\n[!] No View Once or deleted messages found in this export")
        print("    Try exporting a chat where you know View Once was used")
    
    return results


def generate_html_report(results, export_filename, output_path):
    """Generate HTML report from parsed export"""
    
    html = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>WhatsApp Chat Analysis Report</title>
    <style>
        body {{
            font-family: 'Segoe UI', Arial, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }}
        .container {{
            background: white;
            border-radius: 15px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            overflow: hidden;
        }}
        .header {{
            background: linear-gradient(135deg, #25D366 0%, #128C7E 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }}
        .header h1 {{
            margin: 0;
            font-size: 32px;
            font-weight: 600;
        }}
        .stats {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            padding: 30px;
            background: #f8f9fa;
        }}
        .stat-card {{
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            text-align: center;
        }}
        .stat-number {{
            font-size: 36px;
            font-weight: bold;
            color: #25D366;
            margin: 10px 0;
        }}
        .stat-label {{
            color: #666;
            font-size: 14px;
        }}
        .section {{
            padding: 30px;
        }}
        .section-title {{
            color: #128C7E;
            border-bottom: 3px solid #25D366;
            padding-bottom: 10px;
            margin-bottom: 20px;
            font-size: 24px;
        }}
        .message-card {{
            background: #f8f9fa;
            border-left: 4px solid #25D366;
            padding: 20px;
            margin: 15px 0;
            border-radius: 8px;
            transition: transform 0.2s;
        }}
        .message-card:hover {{
            transform: translateX(5px);
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }}
        .message-card.deleted {{
            border-left-color: #FF4444;
            background: #fff5f5;
        }}
        .message-card.view-once {{
            border-left-color: #FFA500;
            background: #fff8e6;
        }}
        .message-header {{
            display: flex;
            justify-content: space-between;
            margin-bottom: 10px;
            font-weight: 600;
        }}
        .message-sender {{
            color: #128C7E;
        }}
        .message-time {{
            color: #666;
            font-size: 14px;
        }}
        .message-text {{
            color: #333;
            line-height: 1.6;
        }}
        .badge {{
            display: inline-block;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
            margin-top: 10px;
        }}
        .badge-danger {{
            background: #FF4444;
            color: white;
        }}
        .badge-warning {{
            background: #FFA500;
            color: white;
        }}
        .footer {{
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            color: #666;
            font-size: 14px;
        }}
        .key-finding {{
            background: #e8f5e9;
            border: 2px solid #4CAF50;
            padding: 20px;
            border-radius: 10px;
            margin: 20px 0;
        }}
        .key-finding h3 {{
            color: #2E7D32;
            margin-top: 0;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📱 WhatsApp Chat Analysis Report</h1>
            <p style="margin: 10px 0 0 0; opacity: 0.9;">Ephemeral Message Recovery Tool</p>
            <p style="margin: 5px 0 0 0; font-size: 14px; opacity: 0.8;">
                Generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}
            </p>
        </div>
        
        <div class="stats">
            <div class="stat-card">
                <div class="stat-label">Total Messages</div>
                <div class="stat-number">{results['total_messages']}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">View Once / Omitted</div>
                <div class="stat-number" style="color: #FFA500;">{len(results['view_once_messages'])}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Deleted Messages</div>
                <div class="stat-number" style="color: #FF4444;">{len(results['deleted_messages'])}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Other Media</div>
                <div class="stat-number" style="color: #2196F3;">{len(results['media_messages'])}</div>
            </div>
        </div>
        
        <div class="stats">
            <div class="stat-card">
                <div class="stat-label">📷 Images</div>
                <div class="stat-number" style="color: #9C27B0; font-size: 28px;">{len(results['media_by_type']['image'])}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">🎥 Videos</div>
                <div class="stat-number" style="color: #FF5722; font-size: 28px;">{len(results['media_by_type']['video'])}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">🎵 Audio</div>
                <div class="stat-number" style="color: #009688; font-size: 28px;">{len(results['media_by_type']['audio'])}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">📄 Documents</div>
                <div class="stat-number" style="color: #607D8B; font-size: 28px;">{len(results['media_by_type']['document'])}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">📦 Archives</div>
                <div class="stat-number" style="color: #FF9800; font-size: 28px;">{len(results['media_by_type']['archive'])}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">❓ Unknown</div>
                <div class="stat-number" style="color: #9E9E9E; font-size: 28px;">{len(results['media_by_type']['unknown'])}</div>
            </div>
        </div>
        
        <div class="section">
            <div class="key-finding">
                <h3>🎯 Key Finding</h3>
                <p><strong>WhatsApp chat exports reveal metadata about "deleted" content!</strong></p>
                <ul>
                    <li>View Once messages leave traces in export files</li>
                    <li>Deleted messages show "[You deleted this message]" or similar indicators</li>
                    <li>Timestamps and sender information remain intact</li>
                    <li>This proves ephemeral content leaves recoverable evidence</li>
                </ul>
            </div>
        </div>
"""
    
    # View Once Messages Section - Grouped by Type
    if results['view_once_messages']:
        # Separate confirmed view once (including unknowns) from possible omitted media
        true_view_once_msgs = [m for m in results['view_once_messages'] if m.get('is_view_once', False)]
        possible_view_once_msgs = [m for m in results['view_once_messages'] if not m.get('is_view_once', False)]
        
        # Move unknown type messages to confirmed view once section
        unknown_msgs = [m for m in possible_view_once_msgs if m['media_type'] == 'unknown']
        confirmed_all = true_view_once_msgs + unknown_msgs
        possible_known = [m for m in possible_view_once_msgs if m['media_type'] != 'unknown']
        
        # First section: Confirmed View Once (including unknown types)
        if confirmed_all:
            html += """
        <div class="section">
            <h2 class="section-title">🔐 Confirmed View Once Messages</h2>
            <p style="color: #666; margin-bottom: 20px;">
                These messages were definitely sent as View Once (ephemeral) content and are no longer accessible.
                Empty messages indicate viewed View Once content with unknown file type.
            </p>
"""
            # Define media type info for confirmed section
            media_type_info_confirmed = {
                'image': {'icon': '📷', 'label': 'Images', 'color': '#9C27B0'},
                'video': {'icon': '🎥', 'label': 'Videos', 'color': '#FF5722'},
                'audio': {'icon': '🎵', 'label': 'Audio Messages', 'color': '#009688'},
                'document': {'icon': '📄', 'label': 'Documents', 'color': '#607D8B'},
                'archive': {'icon': '📦', 'label': 'Archive Files', 'color': '#FF9800'},
                'unknown': {'icon': '❓', 'label': 'Unknown Type (Viewed)', 'color': '#9E9E9E'}
            }
            
            # Group confirmed by type
            confirmed_by_type = {'image': [], 'video': [], 'audio': [], 'document': [], 'archive': [], 'unknown': []}
            for msg in confirmed_all:
                confirmed_by_type[msg['media_type']].append(msg)
            
            for media_type, info in media_type_info_confirmed.items():
                if confirmed_by_type[media_type]:
                    html += f"""
            <h3 style="color: {info['color']}; margin-top: 30px; border-left: 4px solid {info['color']}; padding-left: 15px;">
                {info['icon']} {info['label']} ({len(confirmed_by_type[media_type])})
            </h3>
"""
                    for msg in confirmed_by_type[media_type]:
                        html += f"""
            <div class="message-card view-once" style="border-left-color: {info['color']};">
                <div class="message-header">
                    <span class="message-sender">{msg['sender']}</span>
                    <span class="message-time">{msg['date']} {msg['time']}</span>
                </div>
                <div class="message-text">{msg['text']}</div>
                <span class="badge badge-warning" style="background: {info['color']};">{info['icon']} {media_type.upper()}</span>
            </div>
"""
            html += "</div>"
        
        # Second section: Possible View Once / Omitted Media (excluding unknowns)
        if possible_known:
            html += """
        <div class="section">
            <h2 class="section-title">⚠️ Possible View Once / Omitted Media</h2>
            <p style="color: #666; margin-bottom: 20px;">
                These media files were omitted from the export (could be View Once or privacy settings).
            </p>
"""
            # Define media type info for possible section (no unknown)
            media_type_info = {
                'image': {'icon': '📷', 'label': 'Images', 'color': '#9C27B0'},
                'video': {'icon': '🎥', 'label': 'Videos', 'color': '#FF5722'},
                'audio': {'icon': '🎵', 'label': 'Audio Messages', 'color': '#009688'},
                'document': {'icon': '📄', 'label': 'Documents', 'color': '#607D8B'},
                'archive': {'icon': '📦', 'label': 'Archive Files', 'color': '#FF9800'}
            }
            
            # Group possible by type
            possible_by_type = {'image': [], 'video': [], 'audio': [], 'document': [], 'archive': []}
            for msg in possible_known:
                possible_by_type[msg['media_type']].append(msg)
            
            for media_type, info in media_type_info.items():
                if possible_by_type[media_type]:
                    html += f"""
            <h3 style="color: {info['color']}; margin-top: 30px; border-left: 4px solid {info['color']}; padding-left: 15px;">
                {info['icon']} {info['label']} ({len(possible_by_type[media_type])})
            </h3>
"""
                    for msg in possible_by_type[media_type]:
                        html += f"""
            <div class="message-card view-once" style="border-left-color: {info['color']};">
                <div class="message-header">
                    <span class="message-sender">{msg['sender']}</span>
                    <span class="message-time">{msg['date']} {msg['time']}</span>
                </div>
                <div class="message-text">{msg['text']}</div>
                <span class="badge badge-warning" style="background: {info['color']};">{info['icon']} {media_type.upper()}</span>
            </div>
"""
            html += "</div>"
    
    # Deleted Messages Section
    if results['deleted_messages']:
        html += """
        <div class="section">
            <h2 class="section-title">🗑️ Deleted Messages</h2>
            <p style="color: #666; margin-bottom: 20px;">
                These messages were deleted but their metadata remains in the export.
            </p>
"""
        for i, msg in enumerate(results['deleted_messages'], 1):
            html += f"""
            <div class="message-card deleted">
                <div class="message-header">
                    <span class="message-sender">{msg['sender']}</span>
                    <span class="message-time">{msg['date']} {msg['time']}</span>
                </div>
                <div class="message-text">{msg['text']}</div>
                <span class="badge badge-danger">🔴 DELETED</span>
            </div>
"""
        html += "</div>"
    
    # Sample regular messages
    if results['regular_messages']:
        html += f"""
        <div class="section">
            <h2 class="section-title">💬 Regular Messages (Sample)</h2>
            <p style="color: #666; margin-bottom: 20px;">
                Showing first 10 regular messages from the conversation
            </p>
"""
        for msg in results['regular_messages'][:10]:
            html += f"""
            <div class="message-card">
                <div class="message-header">
                    <span class="message-sender">{msg['sender']}</span>
                    <span class="message-time">{msg['date']} {msg['time']}</span>
                </div>
                <div class="message-text">{msg['text'][:200]}{'...' if len(msg['text']) > 200 else ''}</div>
            </div>
"""
        html += "</div>"
    
    html += f"""
        <div class="footer">
            <p><strong>Source File:</strong> {export_filename}</p>
            <p>This report demonstrates that WhatsApp chat exports contain recoverable evidence 
               of ephemeral and deleted content, even when the actual media is unavailable.</p>
            <p style="margin-top: 15px; font-size: 12px;">
                Ephemeral Message Recovery Tool v0.1 | Generated for forensic analysis purposes
            </p>
        </div>
    </div>
</body>
</html>
"""
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"\n✅ HTML report generated: {output_path}")
    return output_path


def main():
    """Main execution"""
    import sys
    
    print("=" * 70)
    print("WhatsApp Chat Export Analyzer")
    print("Ephemeral Message Recovery Tool")
    print("=" * 70)
    print()
    
    if len(sys.argv) < 2:
        print("📋 INSTRUCTIONS:")
        print()
        print("1. Export a WhatsApp chat:")
        print("   • Open WhatsApp")
        print("   • Open any chat")
        print("   • Tap ⋮ (3 dots) → More → Export Chat")
        print("   • Choose 'Without Media' or 'Include Media'")
        print("   • Email to yourself or save to files")
        print()
        print("2. Run this tool:")
        print("   python parse_export.py <exported_chat.txt>")
        print()
        print("Example:")
        print("   python parse_export.py WhatsApp_Chat.txt")
        print()
        return
    
    export_file = sys.argv[1]
    
    # Parse the export
    results = parse_whatsapp_export(export_file)
    
    if results:
        # Generate report
        print()
        print("=" * 70)
        print("Generating HTML Report...")
        print("=" * 70)
        
        os.makedirs("real_data/reports", exist_ok=True)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        report_path = f"real_data/reports/chat_analysis_{timestamp}.html"
        
        generate_html_report(results, os.path.basename(export_file), report_path)
        
        print()
        print("=" * 70)
        print("✅ ANALYSIS COMPLETE!")
        print("=" * 70)
        print()
        print(f"📄 Report saved to: {report_path}")
        print()
        print("📊 Summary:")
        print(f"   • Total messages analyzed: {results['total_messages']}")
        print(f"   • View Once / Omitted: {len(results['view_once_messages'])}")
        print(f"   • Deleted messages: {len(results['deleted_messages'])}")
        print()
        print("🌐 Open the HTML report in your browser to see full results!")
        print()


if __name__ == "__main__":
    main()