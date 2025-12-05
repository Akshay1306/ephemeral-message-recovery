#!/usr/bin/env python3
"""
parse_export_robust.py
More robust WhatsApp export parser:
- detects several export layouts
- supports multiline messages
- finds deleted/media/view-once indicators
- writes JSON + simple HTML report to real_data/
"""

import re
import sys
import json
from pathlib import Path
from datetime import datetime

INDICATORS = [
    "view once", "view-once", "viewonce", "view once photo", "view once video",
    "<media omitted>", "image omitted", "video omitted", "document omitted",
    "this message was deleted", "you deleted this message", "message deleted",
    "media omitted", "message removed"
]

# common timestamp/message starters:
PATTERNS = [
    # [DD/MM/YYYY, HH:MM(:SS)] Name: Message
    re.compile(r'^\[(\d{1,2}/\d{1,2}/\d{2,4}),\s*(\d{1,2}:\d{2}(?::\d{2})?)\]\s*([^:]+):\s*(.*)$'),
    # DD/MM/YYYY, HH:MM(:SS) - Name: Message   (Android " - " style)
    re.compile(r'^(\d{1,2}/\d{1,2}/\d{2,4}),\s*(\d{1,2}:\d{2}(?::\d{2})?)\s*-\s*([^:]+):\s*(.*)$'),
    # YYYY-MM-DD, HH:MM:SS - Name: Message
    re.compile(r'^(\d{4}-\d{2}-\d{2}),\s*(\d{2}:\d{2}:\d{2})\s*-\s*([^:]+):\s*(.*)$'),
    # Sometimes exports have no separators: "20/10/20 14:32 - Name: msg"
    re.compile(r'^(\d{1,2}/\d{1,2}/\d{2,4})\s+(\d{1,2}:\d{2}(?::\d{2})?)\s*-\s*([^:]+):\s*(.*)$'),
]

def normalize_lines(text):
    # Normalize weird line endings and remove BOM
    if text.startswith('\ufeff'):
        text = text.lstrip('\ufeff')
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    return text.split('\n')

def parse_messages(lines):
    messages = []
    cur = None

    for raw in lines:
        line = raw.strip('\n')
        if not line:
            # preserve blank lines as possible message continuations
            if cur is not None:
                cur['text'] += '\n'
            continue

        m = None
        for pat in PATTERNS:
            m = pat.match(line)
            if m:
                # found start of a new message
                groups = m.groups()
                # groups vary per pattern; common extraction:
                date = groups[0]
                time = groups[1]
                sender = groups[2]
                text = groups[3] if len(groups) > 3 else ''
                # finalize previous
                if cur:
                    messages.append(cur)
                cur = {
                    'date': date.strip(),
                    'time': time.strip(),
                    'sender': sender.strip(),
                    'text': text.strip()
                }
                break

        if not m:
            # If line doesn't start a new message, append to current message (multiline)
            if cur is None:
                # file may start with metadata header; skip or attach as note
                cur = {'date': None, 'time': None, 'sender': None, 'text': line}
            else:
                # append to text preserving newline
                if cur['text']:
                    cur['text'] = cur['text'] + '\n' + line
                else:
                    cur['text'] = line

    if cur:
        messages.append(cur)
    return messages

def find_indicators(messages):
    flagged = []
    for msg in messages:
        txt = (msg.get('text') or '').lower()
        for ind in INDICATORS:
            if ind in txt:
                flagged.append({
                    'date': msg.get('date'),
                    'time': msg.get('time'),
                    'sender': msg.get('sender'),
                    'text': msg.get('text'),
                    'indicator': ind
                })
                break
    return flagged

def to_iso(date_str, time_str):
    if not date_str:
        return None
    # try multiple date formats
    for fmt in ("%d/%m/%Y %H:%M:%S", "%d/%m/%Y %H:%M", "%d/%m/%y %H:%M:%S", "%d/%m/%y %H:%M", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(f"{date_str} {time_str or '00:00:00'}", fmt).isoformat(sep=' ')
        except Exception:
            continue
    # fallback
    return f"{date_str} {time_str or ''}"

def save_json(json_path, messages, flagged):
    out = {'total_messages': len(messages), 'flagged_count': len(flagged), 'flagged': flagged}
    Path(json_path).write_text(json.dumps(out, indent=2), encoding='utf-8')
    return out

def save_html(html_path, flagged, summary):
    rows = []
    for f in flagged:
        iso = to_iso(f.get('date'), f.get('time'))
        rows.append(f"""
        <div style="margin-bottom:12px;padding:10px;border:1px solid #ddd;border-radius:6px;">
            <div><strong>{iso or 'Unknown time'}</strong> — <em>{(f.get('sender') or 'Unknown')}</em></div>
            <div style="margin-top:6px;white-space:pre-wrap">{f.get('text')}</div>
            <div style="margin-top:6px;color:#666"><small>Indicator matched: {f.get('indicator')}</small></div>
        </div>
        """)
    html = f"""<!doctype html>
<html><head><meta charset="utf-8"><title>Chat Export Report</title></head><body style="font-family:Arial,Helvetica,sans-serif;max-width:900px;margin:20px auto">
<header><h1>WhatsApp Chat Export — Findings</h1>
<p>Total messages scanned: {summary['total_messages']} — flagged: {summary['flagged_count']}</p>
<hr></header>
{''.join(rows) if rows else '<p>No flagged messages found.</p>'}
<footer><p style="color:#666">Generated: {datetime.now().isoformat(sep=' ', timespec='seconds')}</p></footer>
</body></html>"""
    Path(html_path).write_text(html, encoding='utf-8')
    return html_path

def main(path_in):
    p = Path(path_in)
    if not p.exists():
        print(f"[!] File not found: {p}")
        return 2
    raw = p.read_text(encoding='utf-8', errors='replace')
    lines = normalize_lines(raw)
    messages = parse_messages(lines)
    flagged = find_indicators(messages)
    in_path = Path(path_in)
    out_dir = in_path.parent if in_path.parent.exists() else Path("real data")
    out_json = out_dir / "chat_report.json"
    out_html = out_dir / "chat_report.html"

    summary = save_json(out_json, messages, flagged)
    save_html(out_html, flagged, summary)
    print("======================================================================")
    print("WhatsApp Chat Export Parser (robust)")
    print("======================================================================")
    print(f"[+] Parsed {len(messages)} messages")
    print(f"[+] Found {len(flagged)} potential view-once/deleted/media messages")
    print(f"[+] JSON report: {out_json}")
    print(f"[+] HTML report: {out_html}")
    if flagged:
        print("\nFlagged examples:")
        for i, f in enumerate(flagged[:10], 1):
            print(f"{i:02d}. {to_iso(f.get('date'), f.get('time'))} | {f.get('sender')}: { (f.get('text') or '')[:80].replace('\\n',' ')} ...")
    return 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        # attempt auto-detect
        candidates = list(Path("real_data").glob("*.txt"))
        if not candidates:
            print("Usage: python parse_export_robust.py <export_file.txt>")
            sys.exit(1)
        path = candidates[0]
        print(f"[Auto] Using {path}")
    else:
        path = Path(sys.argv[1])
    sys.exit(main(path))
