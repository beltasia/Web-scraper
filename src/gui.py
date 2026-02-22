"""GUI Interface for Web Scraper"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import threading
from pathlib import Path
import logging
from datetime import datetime

try:
    from .scraper import WebScraper
    from .extractors import DataExtractor
    from .exporters import DataExporter
    from .pagination import PaginationHandler
    from .reporting import ReportGenerator
except ImportError:
    from scraper import WebScraper
    from extractors import DataExtractor
    from exporters import DataExporter
    from pagination import PaginationHandler
    from reporting import ReportGenerator

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ScraperGUI:
    """GUI for Web Scraper"""
    
    def __init__(self, root):
        """Initialize GUI"""
        self.root = root
        self.root.title("Universal Web Scraper")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        # Configure style
        style = ttk.Style()
        style.theme_use('clam')
        
        self.scraper = None
        self.scraped_data = []
        self.is_running = False
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Create GUI widgets"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky="nsew")
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # --- Input Section ---
        input_frame = ttk.LabelFrame(main_frame, text="Input Settings", padding="10")
        input_frame.grid(row=0, column=0, sticky="ew", pady=10)
        input_frame.columnconfigure(1, weight=1)
        
        ttk.Label(input_frame, text="URL:").grid(row=0, column=0, sticky="w")
        self.url_entry = ttk.Entry(input_frame)
        self.url_entry.grid(row=0, column=1, sticky="ew", padx=5)
        self.url_entry.insert(0, "https://example.com")
        
        ttk.Label(input_frame, text="Rate Limit (req/sec):").grid(row=0, column=2, sticky="w")
        self.rate_limit_var = tk.DoubleVar(value=1.0)
        ttk.Spinbox(input_frame, from_=0.1, to=10.0, textvariable=self.rate_limit_var, width=10).grid(
            row=0, column=3, padx=5
        )
        
        # --- Extraction Settings ---
        ttk.Label(input_frame, text="CSS Selector:").grid(row=1, column=0, sticky="w")
        self.selector_entry = ttk.Entry(input_frame)
        self.selector_entry.grid(row=1, column=1, sticky="ew", padx=5)
        
        ttk.Label(input_frame, text="Extraction Type:").grid(row=1, column=2, sticky="w")
        self.extraction_type = ttk.Combobox(
            input_frame, 
            values=["Text", "Links", "Images", "Tables", "Metadata"],
            state="readonly",
            width=15
        )
        self.extraction_type.grid(row=1, column=3, padx=5)
        self.extraction_type.set("Text")
        
        # --- Control Buttons ---
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=1, column=0, sticky="ew", pady=10)
        
        ttk.Button(button_frame, text="Scrape", command=self._scrape).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Clear", command=self._clear).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Export", command=self._export).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Generate Report", command=self._generate_report).pack(side=tk.LEFT, padx=5)
        
        self.status_var = tk.StringVar(value="Ready")
        ttk.Label(button_frame, textvariable=self.status_var, foreground="green").pack(side=tk.LEFT, padx=10)
        
        # --- Output Area ---
        output_frame = ttk.LabelFrame(main_frame, text="Output", padding="10")
        output_frame.grid(row=2, column=0, sticky="nsew", pady=10)
        output_frame.columnconfigure(0, weight=1)
        output_frame.rowconfigure(0, weight=1)
        
        self.output_text = scrolledtext.ScrolledText(output_frame, height=20, width=100, state=tk.NORMAL)
        self.output_text.grid(row=0, column=0, sticky="nsew")
        
        # Configure text tags for styling
        self.output_text.tag_config("success", foreground="green")
        self.output_text.tag_config("error", foreground="red")
        self.output_text.tag_config("info", foreground="blue")
    
    def _log(self, message: str, tag: str = ""):
        """Log message to output"""
        self.output_text.insert(tk.END, f"{message}\n", tag)
        self.output_text.see(tk.END)
        self.root.update()
    
    def _scrape(self):
        """Start scraping"""
        if self.is_running:
            messagebox.showwarning("Warning", "Scraping already in progress!")
            return
        
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a URL")
            return
        
        # Run in thread to prevent GUI freeze
        thread = threading.Thread(target=self._scrape_thread, args=(url,))
        thread.daemon = True
        thread.start()
    
    def _scrape_thread(self, url: str):
        """Scraping in separate thread"""
        try:
            self.is_running = True
            self.status_var.set("Scraping...")
            self.output_text.delete(1.0, tk.END)
            
            self._log(f"Starting scrape of: {url}", "info")
            
            # Initialize scraper
            self.scraper = WebScraper(rate_limit=self.rate_limit_var.get())
            
            # Fetch URL
            html = self.scraper.fetch_url(url)
            if not html:
                self._log("Failed to fetch URL", "error")
                self.status_var.set("Failed")
                return
            
            self._log(f"Successfully fetched {len(html)} characters", "success")
            
            # Extract data
            extractor = DataExtractor(html, url)
            extraction_type = self.extraction_type.get()
            selector = self.selector_entry.get().strip() or None
            
            self._log(f"\nExtracting {extraction_type.lower()}...", "info")
            
            if extraction_type == "Text":
                result = extractor.extract_text(selector)
                self._log(f"Extracted text:\n{result[:500]}...", "success")
                self.scraped_data = [{"content": result}]
            
            elif extraction_type == "Links":
                result = extractor.extract_links(selector)
                self._log(f"Found {len(result)} links", "success")
                for link in result[:10]:
                    self._log(f"  - {link['text']}: {link['url']}")
                self.scraped_data = result
            
            elif extraction_type == "Images":
                result = extractor.extract_images(selector)
                self._log(f"Found {len(result)} images", "success")
                for img in result[:5]:
                    self._log(f"  - {img['alt']}: {img['url']}")
                self.scraped_data = result
            
            elif extraction_type == "Tables":
                result = extractor.extract_tables(selector)
                self._log(f"Found {len(result)} tables", "success")
                if result:
                    self._log(f"First table has {len(result[0])} rows")
                self.scraped_data = [{'table_data': str(result)}]
            
            elif extraction_type == "Metadata":
                result = extractor.extract_metadata()
                self._log(f"Extracted metadata:", "success")
                for key, value in result.items():
                    self._log(f"  {key}: {value[:100]}")
                self.scraped_data = [result]
            
            self.status_var.set("Ready")
            
        except Exception as e:
            self._log(f"Error: {str(e)}", "error")
            self.status_var.set("Error")
        
        finally:
            self.is_running = False
            if self.scraper:
                self.scraper.close()
    
    def _clear(self):
        """Clear output"""
        self.output_text.delete(1.0, tk.END)
        self.scraped_data = []
    
    def _export(self):
        """Export data"""
        if not self.scraped_data:
            messagebox.showwarning("Warning", "No data to export")
            return
        
        export_type = {
            "CSV": "csv",
            "JSON": "json",
            "Excel": "excel",
            "HTML": "html"
        }
        
        # Simple export to all formats
        try:
            exporter = DataExporter("output")
            
            if isinstance(self.scraped_data, list) and self.scraped_data:
                if isinstance(self.scraped_data[0], dict):
                    paths = {}
                    paths['json'] = exporter.to_json(self.scraped_data, "scrape_result")
                    paths['csv'] = exporter.to_csv(self.scraped_data, "scrape_result")
                    paths['excel'] = exporter.to_excel(self.scraped_data, "scrape_result")
                    paths['html'] = exporter.to_html(self.scraped_data, "scrape_result")
                    
                    message = "Data exported to:\n"
                    for fmt, path in paths.items():
                        message += f"\n{fmt.upper()}: {path}"
                    
                    self._log(message, "success")
                    messagebox.showinfo("Export Successful", message)
        
        except Exception as e:
            self._log(f"Export error: {str(e)}", "error")
            messagebox.showerror("Export Error", str(e))
    
    def _generate_report(self):
        """Generate HTML report"""
        if not self.scraped_data:
            messagebox.showwarning("Warning", "No data for report")
            return
        
        try:
            report = ReportGenerator("Web Scraping Report")
            report.add_statistics({
                'Total Items': len(self.scraped_data),
                'Extraction Type': self.extraction_type.get(),
                'Timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
            
            if self.scraped_data:
                report.add_table("Results", self.scraped_data)
            
            filepath = report.generate()
            self._log(f"Report generated: {filepath}", "success")
            messagebox.showinfo("Success", f"Report generated: {filepath}")
        
        except Exception as e:
            self._log(f"Report error: {str(e)}", "error")
            messagebox.showerror("Error", str(e))


def main():
    """Main entry point"""
    root = tk.Tk()
    gui = ScraperGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
