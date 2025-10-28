# Project Proposal: Ephemeral Message Recovery

## Problem Statement

Messaging apps like WhatsApp, Signal, and Snapchat claim messages are "permanently deleted" or "disappear forever." But in reality, these messages leave traces in:
- Database files (SQLite)
- Cache folders
- Memory dumps
- Notification logs

Current forensic tools like Cellebrite cost $10,000+ and don't specialize in ephemeral messages.

## My Solution

Build a free, open-source tool that specifically targets ephemeral message recovery using:

1. **SQLite Forensics** - Recover from WAL files and freelist pages
2. **Cache Analysis** - Find thumbnails and temp files
3. **Memory Forensics** - Capture before deletion
4. **Correlation** - Combine evidence from multiple sources

## Why It's Different

| Feature | Commercial Tools | My Tool |
|---------|-----------------|---------|
| Focus | General forensics | Ephemeral messages only |
| Cost | $5K-$15K | Free |
| Methods | Basic extraction | WAL/memory/cache |
| Open Source | No | Yes |

## Implementation Plan

### Phase 1 (Current - Week 1-2)
- ✅ Research app architectures
- ✅ Build SQLite parser
- 🔄 Test with WhatsApp databases

### Phase 2 (Week 3-4)
- WAL file recovery
- Cache file scanner
- Basic GUI

### Phase 3 (Week 5-6)
- Add Signal support
- Add Snapchat support
- Memory forensics module

### Phase 4 (Week 7-8)
- Correlation engine
- Report generation
- Testing and documentation

## Challenges I'm Facing

1. **Encryption** - Some apps encrypt their databases
2. **App Updates** - Need to track when apps change their structure
3. **Legal/Ethical** - Need proper disclaimers and responsible use guidelines

## Expected Outcome

A working tool that can recover deleted WhatsApp View Once messages and Signal disappearing messages from Android devices.