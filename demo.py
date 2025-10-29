#!/usr/bin/env python3
"""
Quick demo script for the review presentation
Shows the tool in action
"""

import sys
import os

# Add src to path so we can import our modules
sys.path.insert(0, 'src')

from sqlite_parser import EphemeralMessageParser

def demo():
    """
    Demo for October 30 review
    """
    print("╔" + "═" * 58 + "╗")
    print("║" + " " * 10 + "EPHEMERAL MESSAGE RECOVERY DEMO" + " " * 16 + "║")
    print("║" + " " * 18 + "By [Your Name]" + " " * 27 + "║")
    print("╚" + "═" * 58 + "╝")
    print()
    
    print("📱 What this tool does:")
    print("   Recovers 'deleted' messages from apps like WhatsApp")
    print()
    print("🎯 How it's different:")
    print("   • Commercial tools: Generic, $10K+, black-box")
    print("   • My tool: Specialized, free, open-source")
    print()
    print("🔍 Current capabilities:")
    print("   ✅ WhatsApp View Once message detection")
    print("   ✅ Database structure analysis")
    print("   ✅ Identifies 'deleted' but recoverable messages")
    print()
    
    input("Press Enter to start analysis...")
    print()
    
    # Run the actual parser
    db_path = "test_data/sample_msgstore.db"
    
    if not os.path.exists(db_path):
        print("❌ Sample database not found!")
        print("   Run: cd test_data && python create_sample_db.py")
        return
    
    parser = EphemeralMessageParser(db_path)
    
    if parser.connect():
        print()
        print("🔎 Searching for View Once messages...")
        print()
        
        view_once = parser.find_view_once_messages()
        
        if view_once:
            viewed = [m for m in view_once if m['status'] == 'viewed']
            
            print()
            print("🎉 RESULTS:")
            print(f"   Found {len(view_once)} View Once messages total")
            print(f"   {len(viewed)} were already 'viewed' (supposedly deleted)")
            print()
            print("💡 KEY FINDING:")
            print("   Even though WhatsApp says these messages are 'gone',")
            print("   the database still contains:")
            print("     - Sender information")
            print("     - Timestamp")
            print("     - Media type")
            print("     - Original file URL/path")
            print()
            print("   This proves messages can be recovered! 🔓")
            
            print()
            print("📊 Detailed findings:")
            for i, msg in enumerate(viewed, 1):
                print(f"\n   Message {i}:")
                print(f"   ├─ Chat: {msg['chat']}")
                print(f"   ├─ Time: {msg['timestamp']}")
                print(f"   ├─ Type: {msg['media_type']}")
                print(f"   └─ Status: RECOVERED (was marked deleted)")
        
        parser.close()
    
    print()
    print("─" * 60)
    print("Next steps:")
    print("  • Add cache file scanner (recover actual media)")
    print("  • Parse WAL files (recently deleted messages)")
    print("  • Add Signal support (encrypted databases)")
    print("  • Build correlation engine (combine multiple sources)")
    print("─" * 60)
    print()

if __name__ == "__main__":
    demo()