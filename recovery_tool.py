#!/usr/bin/env python3
"""
Ephemeral Message Recovery Tool
Main entry point for the application

Usage:
    python recovery_tool.py              # Launch GUI
    python recovery_tool.py --cli        # Use CLI mode
    python recovery_tool.py --help       # Show help
"""

import sys
import os
import argparse

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='Ephemeral Message Recovery Tool',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    python recovery_tool.py                    # Launch GUI
    python recovery_tool.py --cli              # Use CLI
    python recovery_tool.py --cli analyze --db msgstore.db --app whatsapp
        """
    )
    
    parser.add_argument('--cli', action='store_true', help='Use command-line interface')
    parser.add_argument('--version', action='version', version='%(prog)s 0.1.0')
    
    args, remaining = parser.parse_known_args()
    
    if args.cli:
        # Use CLI mode
        from cli_interface import CLI
        
        # Re-parse with CLI arguments
        sys.argv = [sys.argv[0]] + remaining
        cli = CLI()
        cli.run()
    else:
        # Launch GUI
        try:
            from gui_interface import main as gui_main
            gui_main()
        except ImportError as e:
            print("[ERROR] GUI dependencies not available")
            print(f"Error: {e}")
            print("\nTry using CLI mode instead:")
            print("  python recovery_tool.py --cli --help")


if __name__ == "__main__":
    main()