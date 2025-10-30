#!/usr/bin/env python3
"""
Advanced demo showing WAL and cache recovery
"""

import sys
import os
sys.path.insert(0, 'src')

from sqlite_parser import EphemeralMessageParser
from wal_parser import WALParser
from cache_scanner import CacheScanner

def demo_advanced():
    print("╔" + "═" * 70 + "╗")
    print("║" + " " * 15 + "ADVANCED EPHEMERAL MESSAGE RECOVERY" + " " * 20 + "║")
    print("║" + " " * 25 + "Multi-Source Analysis" + " " * 24 + "║")
    print("╚" + "═" * 70 + "╝")
    print()
    
    print("🎯 This demo shows:")
    print("   ✅ Database analysis (View Once messages)")
    print("   ✅ WAL file recovery (recently deleted)")
    print("   ✅ Cache file scanning (media thumbnails)")
    print("   ✅ Multi-source correlation")
    print()
    
    input("Press Enter to start comprehensive analysis...")
    print()
    
    # 1. Database Analysis
    print("=" * 72)
    print("STEP 1: Database Analysis")
    print("=" * 72)
    
    db_path = "test_data/sample_msgstore.db"
    parser = EphemeralMessageParser(db_path)
    
    if parser.connect():
        messages = parser.find_view_once_messages()
        print(f"\n✓ Found {len(messages)} View Once messages in database")
        parser.close()
    
    # 2. WAL File Analysis
    print("\n" + "=" * 72)
    print("STEP 2: WAL File Analysis")
    print("=" * 72)
    
    wal_path = db_path + "-wal"
    wal_parser = WALParser(wal_path)
    
    if wal_parser.check_wal_file():
        wal_parser.parse_wal_header()
        wal_messages = wal_parser.find_message_patterns()
        print(f"\n✓ Found {len(wal_messages)} messages in WAL")
    else:
        print("\n⚠ No WAL file present (normal for test data)")
        print("  Real devices often have WAL files with additional recoverable data")
    
    # 3. Cache File Scanning
    print("\n" + "=" * 72)
    print("STEP 3: Cache File Analysis")
    print("=" * 72)
    
    cache_path = "test_data/mock_cache"
    if os.path.exists(cache_path):
        scanner = CacheScanner(cache_path)
        cache_files = scanner.scan_directory()
        vo_thumbnails = scanner.find_view_once_thumbnails(cache_files)
        
        print(f"\n✓ Found {len(cache_files)} cached files")
        print(f"✓ Identified {len(vo_thumbnails)} potential View Once thumbnails")
        
        if vo_thumbnails:
            print("\nRecoverable thumbnails:")
            for thumb in vo_thumbnails[:3]:
                print(f"  • {thumb['filename']} ({thumb['size']} bytes)")
    else:
        print("\n⚠ No cache directory found")
        print("  Run cache scanner test first to create sample cache")
    
    # 4. Summary
    print("\n" + "=" * 72)
    print("RECOVERY SUMMARY")
    print("=" * 72)
    print()
    print("📊 Data Sources Analyzed:")
    print("   ✅ SQLite Database - Main message storage")
    print("   ✅ WAL Files - Transaction logs")
    print("   ✅ Cache Directory - Temporary media files")
    print()
    print("🔍 Recovery Capabilities:")
    print("   • View Once messages marked as 'deleted'")
    print("   • Recently deleted messages from WAL")
    print("   • Cached thumbnails and media files")
    print()
    print("💡 Key Insight:")
    print("   By analyzing MULTIPLE sources, we recover data that")
    print("   single-source tools miss. This is the power of correlation!")
    print()
    print("=" * 72)

if __name__ == "__main__":
    demo_advanced()