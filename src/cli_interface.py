"""
Command-Line Interface for Ephemeral Message Recovery Tool
User-friendly CLI with multiple commands and options
"""

import argparse
import sys
import os
from datetime import datetime

# Import our modules
from sqlite_parser import EphemeralMessageParser
from wal_parser import WALParser
from cache_scanner import CacheScanner
from correlation_engine import CorrelationEngine
from report_generator import ForensicReportGenerator

class CLI:
    """Command-line interface handler"""
    
    def __init__(self):
        self.version = "0.1.0"
        self.parser = self.create_parser()
    
    def create_parser(self):
        """Create argument parser"""
        parser = argparse.ArgumentParser(
            description='Ephemeral Message Recovery Tool - Recover "deleted" messages',
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  # Analyze WhatsApp database
  python cli_interface.py analyze --db msgstore.db --app whatsapp
  
  # Full analysis with cache and WAL
  python cli_interface.py analyze --db msgstore.db --app whatsapp --cache /path/to/cache --include-wal
  
  # Generate report
  python cli_interface.py analyze --db msgstore.db --app whatsapp --report forensic_report.html
  
  # Quick scan
  python cli_interface.py quick-scan --db msgstore.db
            """
        )
        
        parser.add_argument('--version', action='version', version=f'%(prog)s {self.version}')
        
        subparsers = parser.add_subparsers(dest='command', help='Available commands')
        
        # Analyze command
        analyze_parser = subparsers.add_parser('analyze', help='Perform full analysis')
        analyze_parser.add_argument('--db', required=True, help='Path to database file')
        analyze_parser.add_argument('--app', required=True, choices=['whatsapp', 'signal', 'telegram', 'snapchat'], 
                                   help='Application type')
        analyze_parser.add_argument('--cache', help='Path to cache directory')
        analyze_parser.add_argument('--include-wal', action='store_true', help='Include WAL file analysis')
        analyze_parser.add_argument('--report', help='Generate report (specify output path)')
        analyze_parser.add_argument('--format', choices=['text', 'json', 'html'], default='text', 
                                   help='Report format')
        
        # Quick scan command
        quick_parser = subparsers.add_parser('quick-scan', help='Quick database scan')
        quick_parser.add_argument('--db', required=True, help='Path to database file')
        
        # Cache scan command
        cache_parser = subparsers.add_parser('scan-cache', help='Scan cache directory')
        cache_parser.add_argument('--path', required=True, help='Path to cache directory')
        cache_parser.add_argument('--export', help='Export results to JSON')
        
        # Info command
        info_parser = subparsers.add_parser('info', help='Get tool information')
        
        return parser
    
    def run(self):
        """Run CLI with parsed arguments"""
        args = self.parser.parse_args()
        
        if not args.command:
            self.parser.print_help()
            return
        
        # Route to appropriate handler
        if args.command == 'analyze':
            self.handle_analyze(args)
        elif args.command == 'quick-scan':
            self.handle_quick_scan(args)
        elif args.command == 'scan-cache':
            self.handle_cache_scan(args)
        elif args.command == 'info':
            self.handle_info()
    
    def handle_analyze(self, args):
        """Handle full analysis command"""
        self.print_header("FULL ANALYSIS")
        
        print(f"Database: {args.db}")
        print(f"App Type: {args.app}")
        print()
        
        if not os.path.exists(args.db):
            print(f"[ERROR] Database file not found: {args.db}")
            return
        
        # Initialize parser
        parser = EphemeralMessageParser(args.db)
        
        if not parser.connect():
            print("[ERROR] Failed to connect to database")
            return
        
        # Database analysis
        print("=" * 70)
        print("Step 1: Database Analysis")
        print("=" * 70)
        
        messages = parser.get_whatsapp_messages() if args.app == 'whatsapp' else []
        vo_messages = parser.find_view_once_messages() if args.app == 'whatsapp' else []
        
        print(f"\n[+] Found {len(messages)} total messages")
        print(f"[+] Found {len(vo_messages)} View Once messages")
        
        viewed_count = sum(1 for m in vo_messages if m['status'] == 'viewed')
        print(f"[!] {viewed_count} were already viewed (recoverable)")
        
        # WAL analysis
        if args.include_wal:
            print("\n" + "=" * 70)
            print("Step 2: WAL File Analysis")
            print("=" * 70)
            
            wal_parser = WALParser(args.db + "-wal")
            if wal_parser.check_wal_file():
                wal_messages = wal_parser.find_message_patterns()
                print(f"[+] Found {len(wal_messages)} entries in WAL")
        
        # Cache analysis
        if args.cache:
            print("\n" + "=" * 70)
            print("Step 3: Cache Analysis")
            print("=" * 70)
            
            scanner = CacheScanner(args.cache)
            cache_files = scanner.scan_directory()
            vo_cache = scanner.find_view_once_thumbnails(cache_files)
            
            print(f"[+] Found {len(cache_files)} cache files")
            print(f"[+] Identified {len(vo_cache)} potential View Once thumbnails")
        
        # Generate report if requested
        if args.report:
            print("\n" + "=" * 70)
            print("Generating Report")
            print("=" * 70)
            
            report_gen = ForensicReportGenerator()
            report_gen.set_case_info(
                case_number=f"AUTO_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                description=f"{args.app.capitalize()} message recovery",
                analyst="CLI User"
            )
            
            # Add evidence
            report_gen.add_evidence_item(
                item_type="database",
                source_path=args.db,
                description=f"{args.app.capitalize()} message database"
            )
            
            # Add findings
            for msg in vo_messages[:5]:  # Add first 5 as examples
                if msg['status'] == 'viewed':
                    report_gen.add_finding(
                        finding_type="recovered_message",
                        description=f"Recovered View Once message from {msg['chat']}",
                        evidence_ids=["EVIDENCE_001"],
                        confidence=95
                    )
            
            # Generate based on format
            if args.format == 'html':
                report_gen.generate_html_report(args.report)
            elif args.format == 'json':
                report_gen.generate_json_report(args.report)
            else:
                report_gen.generate_text_report(args.report)
            
            print(f"\n[+] Report saved to: {args.report}")
        
        parser.close()
        
        print("\n" + "=" * 70)
        print("Analysis Complete")
        print("=" * 70)
    
    def handle_quick_scan(self, args):
        """Handle quick scan command"""
        self.print_header("QUICK SCAN")
        
        print(f"Database: {args.db}\n")
        
        if not os.path.exists(args.db):
            print(f"[ERROR] Database file not found: {args.db}")
            return
        
        parser = EphemeralMessageParser(args.db)
        
        if parser.connect():
            print(f"[+] App detected: {parser.app_type}")
            tables = parser.get_tables()
            
            if parser.app_type == 'whatsapp':
                vo_messages = parser.find_view_once_messages()
                
                print(f"\n[+] Quick scan complete")
                print(f"    View Once messages: {len(vo_messages)}")
                print(f"    Recoverable: {sum(1 for m in vo_messages if m['status'] == 'viewed')}")
            
            parser.close()
    
    def handle_cache_scan(self, args):
        """Handle cache scan command"""
        self.print_header("CACHE SCAN")
        
        print(f"Cache Path: {args.path}\n")
        
        if not os.path.exists(args.path):
            print(f"[ERROR] Cache directory not found: {args.path}")
            return
        
        scanner = CacheScanner(args.path)
        files = scanner.scan_directory()
        vo_files = scanner.find_view_once_thumbnails(files)
        
        print(f"\n[+] Total files: {len(files)}")
        print(f"[+] View Once candidates: {len(vo_files)}")
        
        if args.export:
            scanner.export_findings(vo_files, args.export)
    
    def handle_info(self):
        """Handle info command"""
        self.print_header("TOOL INFORMATION")
        
        info_text = f"""
Version: {self.version}
Purpose: Recover "deleted" or self-destructing messages from messaging apps

Supported Apps:
  • WhatsApp (View Once messages)
  • Signal (Disappearing messages) - Partial support
  • Telegram (Secret Chats) - Planned
  • Snapchat (Snap recovery) - Planned

Features:
  ✓ SQLite database analysis
  ✓ WAL file recovery
  ✓ Cache file scanning
  ✓ Multi-source correlation
  ✓ Forensic report generation

Usage:
  Run 'python cli_interface.py --help' for detailed usage

Author: Akshay
Project: https://github.com/Akshay1306/ephemeral-message-recovery
"""
        print(info_text)
    
    def print_header(self, title):
        """Print formatted header"""
        print("=" * 70)
        print(f"  {title}")
        print("=" * 70)
        print()


def main():
    """Main entry point"""
    cli = CLI()
    cli.run()


if __name__ == "__main__":
    main()