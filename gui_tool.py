#!/usr/bin/env python3
"""
Ephemeral Message Recovery Tool - GUI Version
==============================================
Graphical interface for analyzing WhatsApp chat exports.

Author: Akshay1306
Version: 1.0.0
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import os
import sys
import threading
from pathlib import Path
from datetime import datetime

# Import the analysis functions from ephemeral_tool
try:
    from ephemeral_tool import (
        parse_whatsapp_export,
        generate_html_report,
        generate_json_report,
        __version__
    )
except ImportError:
    # Fallback if running directly
    import importlib.util
    spec = importlib.util.spec_from_file_location("ephemeral_tool", "ephemeral_tool.py")
    ephemeral_tool = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ephemeral_tool)
    parse_whatsapp_export = ephemeral_tool.parse_whatsapp_export
    generate_html_report = ephemeral_tool.generate_html_report
    generate_json_report = ephemeral_tool.generate_json_report
    __version__ = ephemeral_tool.__version__


class EphemeralRecoveryGUI:
    def __init__(self, root):
        self.root = root
        self.root.title(f"Ephemeral Message Recovery Tool v{__version__}")
        self.root.geometry("900x700")
        self.root.minsize(800, 600)
        
        # Variables
        self.input_file = tk.StringVar()
        self.output_format = tk.StringVar(value="html")
        self.auto_open = tk.BooleanVar(value=True)
        self.results = None
        
        # Configure style
        self.setup_styles()
        
        # Create UI
        self.create_ui()
        
        # Center window
        self.center_window()
    
    def setup_styles(self):
        """Configure ttk styles"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        style.configure('Title.TLabel', font=('Segoe UI', 16, 'bold'), foreground='#667eea')
        style.configure('Subtitle.TLabel', font=('Segoe UI', 10), foreground='#666')
        style.configure('Header.TLabel', font=('Segoe UI', 11, 'bold'), foreground='#333')
        style.configure('Info.TLabel', font=('Segoe UI', 9), foreground='#666')
        style.configure('Success.TLabel', font=('Segoe UI', 10, 'bold'), foreground='#2E7D32')
        style.configure('Error.TLabel', font=('Segoe UI', 10, 'bold'), foreground='#D32F2F')
        
        # Buttons
        style.configure('Primary.TButton', font=('Segoe UI', 10, 'bold'))
        style.configure('Secondary.TButton', font=('Segoe UI', 9))
    
    def create_ui(self):
        """Create the user interface"""
        # Header
        header_frame = ttk.Frame(self.root, padding="20")
        header_frame.pack(fill=tk.X)
        
        title_label = ttk.Label(
            header_frame,
            text="📱 Ephemeral Message Recovery Tool",
            style='Title.TLabel'
        )
        title_label.pack()
        
        subtitle_label = ttk.Label(
            header_frame,
            text="Analyze WhatsApp chat exports to find View Once and deleted messages",
            style='Subtitle.TLabel'
        )
        subtitle_label.pack(pady=(5, 0))
        
        # Separator
        ttk.Separator(self.root, orient='horizontal').pack(fill=tk.X, padx=20)
        
        # Main content area
        content_frame = ttk.Frame(self.root, padding="20")
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # File Selection Section
        self.create_file_selection(content_frame)
        
        # Options Section
        self.create_options_section(content_frame)
        
        # Action Buttons
        self.create_action_buttons(content_frame)
        
        # Results Section
        self.create_results_section(content_frame)
        
        # Status Bar
        self.create_status_bar()
    
    def create_file_selection(self, parent):
        """Create file selection section"""
        file_frame = ttk.LabelFrame(parent, text="📁 Input File", padding="15")
        file_frame.pack(fill=tk.X, pady=(0, 15))
        
        # File path entry
        path_frame = ttk.Frame(file_frame)
        path_frame.pack(fill=tk.X)
        
        self.path_entry = ttk.Entry(path_frame, textvariable=self.input_file, width=60)
        self.path_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        browse_btn = ttk.Button(
            path_frame,
            text="Browse...",
            command=self.browse_file,
            style='Secondary.TButton'
        )
        browse_btn.pack(side=tk.RIGHT)
        
        # Help text
        help_label = ttk.Label(
            file_frame,
            text="💡 Select a WhatsApp chat export file (usually named chat.txt)",
            style='Info.TLabel'
        )
        help_label.pack(pady=(10, 0), anchor=tk.W)
    
    def create_options_section(self, parent):
        """Create options section"""
        options_frame = ttk.LabelFrame(parent, text="⚙️ Options", padding="15")
        options_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Output format
        format_frame = ttk.Frame(options_frame)
        format_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(format_frame, text="Report Format:", style='Header.TLabel').pack(side=tk.LEFT, padx=(0, 15))
        
        ttk.Radiobutton(
            format_frame,
            text="📄 HTML Report (Visual)",
            variable=self.output_format,
            value="html"
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Radiobutton(
            format_frame,
            text="📊 JSON Export (Data)",
            variable=self.output_format,
            value="json"
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Radiobutton(
            format_frame,
            text="🔄 Both Formats",
            variable=self.output_format,
            value="both"
        ).pack(side=tk.LEFT, padx=5)
        
        # Auto-open checkbox
        ttk.Checkbutton(
            options_frame,
            text="🌐 Automatically open HTML report in browser",
            variable=self.auto_open
        ).pack(anchor=tk.W)
    
    def create_action_buttons(self, parent):
        """Create action buttons"""
        button_frame = ttk.Frame(parent)
        button_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.analyze_btn = ttk.Button(
            button_frame,
            text="🔍 Analyze Chat",
            command=self.analyze_chat,
            style='Primary.TButton'
        )
        self.analyze_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.clear_btn = ttk.Button(
            button_frame,
            text="🗑️ Clear Results",
            command=self.clear_results,
            style='Secondary.TButton'
        )
        self.clear_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(
            button_frame,
            text="📂 Open Reports Folder",
            command=self.open_reports_folder,
            style='Secondary.TButton'
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(
            button_frame,
            text="❓ Help",
            command=self.show_help,
            style='Secondary.TButton'
        ).pack(side=tk.RIGHT)
    
    def create_results_section(self, parent):
        """Create results display section"""
        results_frame = ttk.LabelFrame(parent, text="📊 Analysis Results", padding="15")
        results_frame.pack(fill=tk.BOTH, expand=True)
        
        # Results text area with scrollbar
        self.results_text = scrolledtext.ScrolledText(
            results_frame,
            wrap=tk.WORD,
            width=80,
            height=15,
            font=('Consolas', 9),
            bg='#f8f9fa',
            fg='#333'
        )
        self.results_text.pack(fill=tk.BOTH, expand=True)
        
        # Configure text tags for colors
        self.results_text.tag_configure('header', foreground='#667eea', font=('Consolas', 10, 'bold'))
        self.results_text.tag_configure('success', foreground='#2E7D32', font=('Consolas', 9, 'bold'))
        self.results_text.tag_configure('warning', foreground='#F57C00', font=('Consolas', 9, 'bold'))
        self.results_text.tag_configure('error', foreground='#D32F2F', font=('Consolas', 9, 'bold'))
        self.results_text.tag_configure('info', foreground='#1976D2')
        
        # Disable editing
        self.results_text.config(state=tk.DISABLED)
    
    def create_status_bar(self):
        """Create status bar"""
        self.status_bar = ttk.Label(
            self.root,
            text="Ready",
            relief=tk.SUNKEN,
            anchor=tk.W,
            padding=(10, 5)
        )
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def center_window(self):
        """Center the window on screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def browse_file(self):
        """Open file browser dialog"""
        filename = filedialog.askopenfilename(
            title="Select WhatsApp Chat Export",
            filetypes=[
                ("Text files", "*.txt"),
                ("All files", "*.*")
            ],
            initialdir=os.path.expanduser("~")
        )
        
        if filename:
            self.input_file.set(filename)
            self.update_status(f"Selected: {os.path.basename(filename)}")
    
    def analyze_chat(self):
        """Analyze the chat file"""
        # Validate input
        if not self.input_file.get():
            messagebox.showerror("Error", "Please select a chat export file first!")
            return
        
        if not os.path.exists(self.input_file.get()):
            messagebox.showerror("Error", "Selected file does not exist!")
            return
        
        # Disable analyze button
        self.analyze_btn.config(state=tk.DISABLED)
        self.update_status("Analyzing chat export...")
        
        # Run analysis in separate thread to keep UI responsive
        thread = threading.Thread(target=self._perform_analysis, daemon=True)
        thread.start()
    
    def _perform_analysis(self):
        """Perform the actual analysis (runs in separate thread)"""
        try:
            input_file = self.input_file.get()
            
            # Parse the file
            self.root.after(0, self.update_status, "Parsing messages...")
            results = parse_whatsapp_export(input_file, verbose=False)
            
            if not results:
                self.root.after(0, lambda: messagebox.showerror(
                    "Error",
                    "Failed to parse chat export. Please check the file format."
                ))
                self.root.after(0, lambda: self.analyze_btn.config(state=tk.NORMAL))
                self.root.after(0, self.update_status, "Analysis failed")
                return
            
            self.results = results
            
            # Generate reports
            self.root.after(0, self.update_status, "Generating reports...")
            
            # Create reports directory
            reports_dir = Path('reports')
            reports_dir.mkdir(exist_ok=True)
            
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            base_name = f"chat_analysis_{timestamp}"
            
            generated_files = []
            output_format = self.output_format.get()
            
            # Generate HTML
            if output_format in ['html', 'both']:
                html_file = reports_dir / f"{base_name}.html"
                if generate_html_report(results, html_file, input_file):
                    generated_files.append(('HTML', str(html_file)))
            
            # Generate JSON
            if output_format in ['json', 'both']:
                json_file = reports_dir / f"{base_name}.json"
                if generate_json_report(results, json_file):
                    generated_files.append(('JSON', str(json_file)))
            
            # Display results
            self.root.after(0, self.display_results, results, generated_files)
            
            # Auto-open HTML report
            if self.auto_open.get() and output_format in ['html', 'both']:
                html_file = next((f[1] for f in generated_files if f[0] == 'HTML'), None)
                if html_file:
                    self.root.after(0, lambda: self.open_file(html_file))
            
            self.root.after(0, self.update_status, "Analysis complete!")
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror(
                "Error",
                f"An error occurred during analysis:\n{str(e)}"
            ))
            self.root.after(0, self.update_status, "Analysis failed")
        
        finally:
            self.root.after(0, lambda: self.analyze_btn.config(state=tk.NORMAL))
    
    def display_results(self, results, generated_files):
        """Display analysis results in the text area"""
        self.results_text.config(state=tk.NORMAL)
        self.results_text.delete(1.0, tk.END)
        
        # Header
        self.results_text.insert(tk.END, "=" * 70 + "\n")
        self.results_text.insert(tk.END, "📊 ANALYSIS RESULTS\n", 'header')
        self.results_text.insert(tk.END, "=" * 70 + "\n\n")
        
        # Summary statistics
        self.results_text.insert(tk.END, f"Total Messages: {results['total_messages']}\n\n")
        
        true_view_once = [m for m in results['view_once_messages'] if m.get('is_view_once', False)]
        possible_view_once = [m for m in results['view_once_messages'] if not m.get('is_view_once', False)]
        
        self.results_text.insert(tk.END, "🔐 VIEW ONCE MEDIA (Ephemeral Content): ", 'warning')
        self.results_text.insert(tk.END, f"{len(true_view_once)}\n")
        
        self.results_text.insert(tk.END, "⚠️  Possible View Once / Omitted Media: ", 'info')
        self.results_text.insert(tk.END, f"{len(possible_view_once)}\n\n")
        
        # Media type breakdown
        self.results_text.insert(tk.END, "📁 MEDIA TYPE BREAKDOWN:\n", 'header')
        self.results_text.insert(tk.END, f"  📷 Images: {len(results['media_by_type']['image'])}\n")
        self.results_text.insert(tk.END, f"  🎥 Videos: {len(results['media_by_type']['video'])}\n")
        self.results_text.insert(tk.END, f"  🎵 Audio: {len(results['media_by_type']['audio'])}\n")
        self.results_text.insert(tk.END, f"  📄 Documents: {len(results['media_by_type']['document'])}\n")
        self.results_text.insert(tk.END, f"  📦 Archives: {len(results['media_by_type']['archive'])}\n")
        self.results_text.insert(tk.END, f"  ❓ Unknown: {len(results['media_by_type']['unknown'])}\n\n")
        
        self.results_text.insert(tk.END, f"🗑️  Deleted Messages: {len(results['deleted_messages'])}\n")
        self.results_text.insert(tk.END, f"📎 Other Media: {len(results['media_messages'])}\n")
        self.results_text.insert(tk.END, f"💬 Regular Messages: {len(results['regular_messages'])}\n\n")
        
        # Sample View Once messages
        if true_view_once:
            self.results_text.insert(tk.END, "=" * 70 + "\n")
            self.results_text.insert(tk.END, "🔐 CONFIRMED VIEW ONCE MESSAGES (Top 5)\n", 'header')
            self.results_text.insert(tk.END, "=" * 70 + "\n\n")
            
            for i, msg in enumerate(true_view_once[:5], 1):
                icon = {'image': '📷', 'video': '🎥', 'audio': '🎵', 'document': '📄', 'archive': '📦', 'unknown': '❓'}[msg['media_type']]
                self.results_text.insert(tk.END, f"[{i}] {icon} {msg['media_type'].upper()}\n", 'warning')
                self.results_text.insert(tk.END, f"    Date/Time: {msg['date']} {msg['time']}\n")
                self.results_text.insert(tk.END, f"    From: {msg['sender']}\n")
                content = msg['text'][:80] + '...' if len(msg['text']) > 80 else msg['text']
                self.results_text.insert(tk.END, f"    Content: {content}\n")
                self.results_text.insert(tk.END, f"    🔥 NO LONGER ACCESSIBLE\n\n")
            
            if len(true_view_once) > 5:
                self.results_text.insert(tk.END, f"... and {len(true_view_once) - 5} more View Once messages\n\n")
        
        # Generated files
        self.results_text.insert(tk.END, "=" * 70 + "\n")
        self.results_text.insert(tk.END, "✅ GENERATED REPORTS\n", 'success')
        self.results_text.insert(tk.END, "=" * 70 + "\n\n")
        
        for report_type, filepath in generated_files:
            self.results_text.insert(tk.END, f"✅ {report_type} Report: ", 'success')
            self.results_text.insert(tk.END, f"{filepath}\n")
        
        self.results_text.insert(tk.END, "\n🌐 Open the HTML report to see full interactive results!\n", 'info')
        
        self.results_text.config(state=tk.DISABLED)
    
    def clear_results(self):
        """Clear the results display"""
        self.results_text.config(state=tk.NORMAL)
        self.results_text.delete(1.0, tk.END)
        self.results_text.config(state=tk.DISABLED)
        self.results = None
        self.update_status("Results cleared")
    
    def open_reports_folder(self):
        """Open the reports folder in file explorer"""
        reports_dir = Path('reports')
        reports_dir.mkdir(exist_ok=True)
        
        if sys.platform == 'win32':
            os.startfile(reports_dir)
        elif sys.platform == 'darwin':
            os.system(f'open "{reports_dir}"')
        else:
            os.system(f'xdg-open "{reports_dir}"')
        
        self.update_status("Opened reports folder")
    
    def open_file(self, filepath):
        """Open a file with default application"""
        try:
            if sys.platform == 'win32':
                os.startfile(filepath)
            elif sys.platform == 'darwin':
                os.system(f'open "{filepath}"')
            else:
                os.system(f'xdg-open "{filepath}"')
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open file:\n{str(e)}")
    
    def show_help(self):
        """Show help dialog"""
        help_text = """📱 Ephemeral Message Recovery Tool - Help

HOW TO USE:
1. Export a WhatsApp chat (Settings → Chats → Export chat → Without media)
2. Click "Browse" to select the exported chat.txt file
3. Choose your preferred report format (HTML/JSON/Both)
4. Click "Analyze Chat" to process the file
5. View results in the results panel
6. Open the generated reports for detailed analysis

WHAT IT DETECTS:
• View Once messages (ephemeral content)
• Deleted messages
• Media types (Images, Videos, Audio, Documents, Archives)
• Message timestamps and senders

REPORTS:
• HTML: Beautiful visual report for viewing in browser
• JSON: Machine-readable data for further analysis

TIPS:
• Empty messages indicate viewed View Once content
• Unknown types are viewed View Once with no filename info
• Most recent messages appear first
• All reports are saved in the 'reports/' folder

For more information, see USAGE.md or README.md
        """
        
        # Create help window
        help_window = tk.Toplevel(self.root)
        help_window.title("Help - Ephemeral Message Recovery Tool")
        help_window.geometry("600x500")
        
        # Help text
        text_widget = scrolledtext.ScrolledText(
            help_window,
            wrap=tk.WORD,
            font=('Segoe UI', 10),
            padx=20,
            pady=20
        )
        text_widget.pack(fill=tk.BOTH, expand=True)
        text_widget.insert(1.0, help_text)
        text_widget.config(state=tk.DISABLED)
        
        # Close button
        ttk.Button(
            help_window,
            text="Close",
            command=help_window.destroy
        ).pack(pady=10)
    
    def update_status(self, message):
        """Update status bar"""
        self.status_bar.config(text=message)


def main():
    """Main entry point for GUI"""
    root = tk.Tk()
    app = EphemeralRecoveryGUI(root)
    root.mainloop()


if __name__ == '__main__':
    main()
