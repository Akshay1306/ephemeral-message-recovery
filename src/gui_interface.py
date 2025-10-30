"""
Graphical User Interface for Ephemeral Message Recovery Tool
Built with tkinter for cross-platform compatibility
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
import os
from datetime import datetime

from sqlite_parser import EphemeralMessageParser
from wal_parser import WALParser
from cache_scanner import CacheScanner
from report_generator import ForensicReportGenerator


class RecoveryToolGUI:
    """Main GUI application"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Ephemeral Message Recovery Tool")
        self.root.geometry("900x700")
        
        # Variables
        self.db_path = tk.StringVar()
        self.cache_path = tk.StringVar()
        self.app_type = tk.StringVar(value="whatsapp")
        self.include_wal = tk.BooleanVar(value=False)
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the user interface"""
        # Title Frame
        title_frame = tk.Frame(self.root, bg="#2c3e50", height=80)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame,
            text="Ephemeral Message Recovery Tool",
            font=("Arial", 20, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        title_label.pack(pady=20)
        
        # Main container
        main_container = tk.Frame(self.root, padx=20, pady=20)
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # Input Section
        input_frame = ttk.LabelFrame(main_container, text="Input Files", padding=15)
        input_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Database file
        tk.Label(input_frame, text="Database File:").grid(row=0, column=0, sticky=tk.W, pady=5)
        tk.Entry(input_frame, textvariable=self.db_path, width=50).grid(row=0, column=1, padx=5, pady=5)
        tk.Button(input_frame, text="Browse", command=self.browse_database).grid(row=0, column=2, pady=5)
        
        # Cache directory
        tk.Label(input_frame, text="Cache Directory:").grid(row=1, column=0, sticky=tk.W, pady=5)
        tk.Entry(input_frame, textvariable=self.cache_path, width=50).grid(row=1, column=1, padx=5, pady=5)
        tk.Button(input_frame, text="Browse", command=self.browse_cache).grid(row=1, column=2, pady=5)
        
        # Options Section
        options_frame = ttk.LabelFrame(main_container, text="Options", padding=15)
        options_frame.pack(fill=tk.X, pady=(0, 10))
        
        # App type
        tk.Label(options_frame, text="App Type:").grid(row=0, column=0, sticky=tk.W, pady=5)
        app_combo = ttk.Combobox(
            options_frame,
            textvariable=self.app_type,
            values=["whatsapp", "signal", "telegram", "snapchat"],
            state="readonly",
            width=20
        )
        app_combo.grid(row=0, column=1, sticky=tk.W, padx=5, pady=5)
        
        # Include WAL
        tk.Checkbutton(
            options_frame,
            text="Include WAL file analysis",
            variable=self.include_wal
        ).grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=5)
        
        # Action Buttons
        button_frame = tk.Frame(main_container)
        button_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Button(
            button_frame,
            text="Quick Scan",
            command=self.quick_scan,
            bg="#3498db",
            fg="white",
            font=("Arial", 10, "bold"),
            width=15,
            height=2
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_frame,
            text="Full Analysis",
            command=self.full_analysis,
            bg="#27ae60",
            fg="white",
            font=("Arial", 10, "bold"),
            width=15,
            height=2
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_frame,
            text="Generate Report",
            command=self.generate_report,
            bg="#e67e22",
            fg="white",
            font=("Arial", 10, "bold"),
            width=15,
            height=2
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_frame,
            text="Clear",
            command=self.clear_output,
            bg="#95a5a6",
            fg="white",
            font=("Arial", 10, "bold"),
            width=15,
            height=2
        ).pack(side=tk.LEFT, padx=5)
        
        # Output Section
        output_frame = ttk.LabelFrame(main_container, text="Analysis Output", padding=10)
        output_frame.pack(fill=tk.BOTH, expand=True)
        
        self.output_text = scrolledtext.ScrolledText(
            output_frame,
            wrap=tk.WORD,
            font=("Consolas", 9),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        self.output_text.pack(fill=tk.BOTH, expand=True)
        
        # Progress bar
        self.progress = ttk.Progressbar(main_container, mode='indeterminate')
        self.progress.pack(fill=tk.X, pady=(10, 0))
        
        # Status bar
        self.status_label = tk.Label(
            self.root,
            text="Ready",
            bd=1,
            relief=tk.SUNKEN,
            anchor=tk.W,
            bg="#ecf0f1"
        )
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X)
    
    def browse_database(self):
        """Browse for database file"""
        filename = filedialog.askopenfilename(
            title="Select Database File",
            filetypes=[("Database files", "*.db"), ("All files", "*.*")]
        )
        if filename:
            self.db_path.set(filename)
    
    def browse_cache(self):
        """Browse for cache directory"""
        directory = filedialog.askdirectory(title="Select Cache Directory")
        if directory:
            self.cache_path.set(directory)
    
    def log(self, message):
        """Log message to output"""
        self.output_text.insert(tk.END, message + "\n")
        self.output_text.see(tk.END)
        self.root.update()
    
    def set_status(self, message):
        """Update status bar"""
        self.status_label.config(text=message)
        self.root.update()
    
    def clear_output(self):
        """Clear output text"""
        self.output_text.delete(1.0, tk.END)
        self.set_status("Ready")
    
    def validate_inputs(self):
        """Validate required inputs"""
        if not self.db_path.get():
            messagebox.showerror("Error", "Please select a database file")
            return False
        
        if not os.path.exists(self.db_path.get()):
            messagebox.showerror("Error", "Database file not found")
            return False
        
        return True
    
    def quick_scan(self):
        """Perform quick scan"""
        if not self.validate_inputs():
            return
        
        self.clear_output()
        self.progress.start()
        self.set_status("Running quick scan...")
        
        def scan_thread():
            try:
                self.log("=" * 70)
                self.log("QUICK SCAN")
                self.log("=" * 70)
                self.log(f"Database: {self.db_path.get()}")
                self.log(f"App Type: {self.app_type.get()}")
                self.log("")
                
                parser = EphemeralMessageParser(self.db_path.get())
                
                if parser.connect():
                    self.log(f"[+] Connected successfully")
                    self.log(f"[+] Detected app: {parser.app_type}")
                    
                    tables = parser.get_tables()
                    self.log(f"[+] Found {len(tables)} tables")
                    
                    if parser.app_type == 'whatsapp':
                        vo_messages = parser.find_view_once_messages()
                        self.log(f"\n[+] View Once messages: {len(vo_messages)}")
                        
                        viewed = sum(1 for m in vo_messages if m['status'] == 'viewed')
                        self.log(f"[!] Recoverable: {viewed}")
                    
                    parser.close()
                    self.log("\n[+] Quick scan complete")
                    self.set_status("Quick scan complete")
                else:
                    self.log("[-] Failed to connect to database")
                    self.set_status("Scan failed")
                
            except Exception as e:
                self.log(f"\n[ERROR] {str(e)}")
                self.set_status("Error occurred")
            finally:
                self.progress.stop()
        
        thread = threading.Thread(target=scan_thread)
        thread.start()
    
    def full_analysis(self):
        """Perform full analysis"""
        if not self.validate_inputs():
            return
        
        self.clear_output()
        self.progress.start()
        self.set_status("Running full analysis...")
        
        def analysis_thread():
            try:
                self.log("=" * 70)
                self.log("FULL ANALYSIS")
                self.log("=" * 70)
                self.log(f"Database: {self.db_path.get()}")
                self.log(f"App Type: {self.app_type.get()}")
                self.log(f"Include WAL: {self.include_wal.get()}")
                self.log("")
                
                # Database Analysis
                self.log("Step 1: Database Analysis")
                self.log("-" * 70)
                
                parser = EphemeralMessageParser(self.db_path.get())
                
                if parser.connect():
                    messages = parser.get_whatsapp_messages()
                    self.log(f"[+] Total messages: {len(messages)}")
                    
                    vo_messages = parser.find_view_once_messages()
                    self.log(f"[+] View Once messages: {len(vo_messages)}")
                    
                    viewed = sum(1 for m in vo_messages if m['status'] == 'viewed')
                    self.log(f"[!] Recoverable: {viewed}")
                    
                    parser.close()
                
                # WAL Analysis
                if self.include_wal.get():
                    self.log("\nStep 2: WAL File Analysis")
                    self.log("-" * 70)
                    
                    wal_parser = WALParser(self.db_path.get() + "-wal")
                    if wal_parser.check_wal_file():
                        wal_parser.parse_wal_header()
                        wal_messages = wal_parser.find_message_patterns()
                        self.log(f"[+] WAL entries: {len(wal_messages)}")
                    else:
                        self.log("[!] No WAL file found")
                
                # Cache Analysis
                if self.cache_path.get() and os.path.exists(self.cache_path.get()):
                    self.log("\nStep 3: Cache Analysis")
                    self.log("-" * 70)
                    
                    scanner = CacheScanner(self.cache_path.get())
                    cache_files = scanner.scan_directory()
                    vo_cache = scanner.find_view_once_thumbnails(cache_files)
                    
                    self.log(f"[+] Cache files: {len(cache_files)}")
                    self.log(f"[+] View Once candidates: {len(vo_cache)}")
                
                self.log("\n" + "=" * 70)
                self.log("Analysis Complete")
                self.log("=" * 70)
                self.set_status("Analysis complete")
                
            except Exception as e:
                self.log(f"\n[ERROR] {str(e)}")
                self.set_status("Error occurred")
            finally:
                self.progress.stop()
        
        thread = threading.Thread(target=analysis_thread)
        thread.start()
    
    def generate_report(self):
        """Generate forensic report"""
        if not self.validate_inputs():
            return
        
        # Ask for output location
        output_file = filedialog.asksaveasfilename(
            title="Save Report As",
            defaultextension=".html",
            filetypes=[
                ("HTML files", "*.html"),
                ("JSON files", "*.json"),
                ("Text files", "*.txt"),
                ("All files", "*.*")
            ]
        )
        
        if not output_file:
            return
        
        self.progress.start()
        self.set_status("Generating report...")
        
        def report_thread():
            try:
                self.log("\nGenerating forensic report...")
                
                # Create report
                report_gen = ForensicReportGenerator()
                report_gen.set_case_info(
                    case_number=f"GUI_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                    description=f"{self.app_type.get().capitalize()} message recovery",
                    analyst="GUI User"
                )
                
                # Add evidence
                report_gen.add_evidence_item(
                    item_type="database",
                    source_path=self.db_path.get(),
                    description=f"{self.app_type.get().capitalize()} database"
                )
                
                # Generate based on extension
                ext = os.path.splitext(output_file)[1].lower()
                
                if ext == '.html':
                    report_gen.generate_html_report(output_file)
                elif ext == '.json':
                    report_gen.generate_json_report(output_file)
                else:
                    report_gen.generate_text_report(output_file)
                
                self.log(f"[+] Report saved to: {output_file}")
                self.set_status("Report generated")
                
                messagebox.showinfo("Success", f"Report saved to:\n{output_file}")
                
            except Exception as e:
                self.log(f"\n[ERROR] {str(e)}")
                self.set_status("Error generating report")
                messagebox.showerror("Error", f"Failed to generate report:\n{str(e)}")
            finally:
                self.progress.stop()
        
        thread = threading.Thread(target=report_thread)
        thread.start()


def main():
    """Main entry point for GUI"""
    root = tk.Tk()
    app = RecoveryToolGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()