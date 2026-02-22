"""Data export functionality"""

import json
import csv
import pandas as pd
from pathlib import Path
from typing import List, Dict, Any, Optional, Union
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class DataExporter:
    """Export scraped data to various formats"""
    
    def __init__(self, output_dir: str = "output"):
        """
        Initialize exporter
        
        Args:
            output_dir: Output directory for exported files
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        logger.info(f"DataExporter initialized with output dir: {output_dir}")
    
    def _get_filename(self, name: str, extension: str) -> Path:
        """Generate unique filename with timestamp"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{name}_{timestamp}.{extension}"
        return self.output_dir / filename
    
    def to_json(self, data: Union[List[Dict[str, Any]], Dict[str, Any]], 
                filename: str = "data", pretty: bool = True) -> Path:
        """
        Export data to JSON
        
        Args:
            data: Data to export
            filename: Output filename (without extension)
            pretty: Format JSON nicely
            
        Returns:
            Path to exported file
        """
        try:
            filepath = self._get_filename(filename, "json")
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2 if pretty else None)
            
            logger.info(f"Data exported to JSON: {filepath}")
            return filepath
        except Exception as e:
            logger.error(f"Error exporting to JSON: {e}")
            raise
    
    def to_csv(self, data: List[Dict[str, Any]], filename: str = "data") -> Path:
        """
        Export data to CSV
        
        Args:
            data: List of dictionaries
            filename: Output filename (without extension)
            
        Returns:
            Path to exported file
        """
        try:
            filepath = self._get_filename(filename, "csv")
            
            if not data:
                logger.warning("No data to export to CSV")
                return filepath
            
            # Get all keys from all dictionaries
            all_keys = set()
            for item in data:
                all_keys.update(item.keys())
            keys = sorted(list(all_keys))
            
            with open(filepath, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=keys)
                writer.writeheader()
                writer.writerows(data)
            
            logger.info(f"Data exported to CSV: {filepath}")
            return filepath
        except Exception as e:
            logger.error(f"Error exporting to CSV: {e}")
            raise
    
    def to_excel(self, data: Union[List[Dict[str, Any]], Dict[str, List[Dict[str, Any]]]], 
                 filename: str = "data") -> Path:
        """
        Export data to Excel
        
        Args:
            data: List of dicts or dict of {sheet_name: data}
            filename: Output filename (without extension)
            
        Returns:
            Path to exported file
        """
        try:
            filepath = self._get_filename(filename, "xlsx")
            
            if isinstance(data, list):
                # Single sheet
                df = pd.DataFrame(data)
                df.to_excel(filepath, sheet_name="Sheet1", index=False)
            else:
                # Multiple sheets
                with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
                    for sheet_name, sheet_data in data.items():
                        df = pd.DataFrame(sheet_data)
                        df.to_excel(writer, sheet_name=sheet_name, index=False)
            
            logger.info(f"Data exported to Excel: {filepath}")
            return filepath
        except Exception as e:
            logger.error(f"Error exporting to Excel: {e}")
            raise
    
    def to_html(self, data: Union[List[Dict[str, Any]], Dict[str, Any]], 
                filename: str = "data") -> Path:
        """
        Export data to HTML
        
        Args:
            data: Data to export
            filename: Output filename (without extension)
            
        Returns:
            Path to exported file
        """
        try:
            filepath = self._get_filename(filename, "html")
            
            if isinstance(data, list) and data and isinstance(data[0], dict):
                df = pd.DataFrame(data)
                html_content = df.to_html(index=False)
            elif isinstance(data, dict):
                # Create HTML table from dict
                html_content = "<table border='1'>"
                for key, value in data.items():
                    html_content += f"<tr><td>{key}</td><td>{value}</td></tr>"
                html_content += "</table>"
            else:
                html_content = str(data)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(f"<!DOCTYPE html><html><body>{html_content}</body></html>")
            
            logger.info(f"Data exported to HTML: {filepath}")
            return filepath
        except Exception as e:
            logger.error(f"Error exporting to HTML: {e}")
            raise
    
    def to_markdown(self, data: Union[List[Dict[str, Any]], Dict[str, Any]], 
                   filename: str = "data") -> Path:
        """
        Export data to Markdown
        
        Args:
            data: Data to export
            filename: Output filename (without extension)
            
        Returns:
            Path to exported file
        """
        try:
            filepath = self._get_filename(filename, "md")
            
            markdown_content = ""
            
            if isinstance(data, list) and data and isinstance(data[0], dict):
                df = pd.DataFrame(data)
                markdown_content = df.to_markdown(index=False)
            elif isinstance(data, dict):
                markdown_content = "| Key | Value |\n|-----|-------|\n"
                for key, value in data.items():
                    markdown_content += f"| {key} | {value} |\n"
            else:
                markdown_content = f"```\n{str(data)}\n```"
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(markdown_content or "No data to export")
            
            logger.info(f"Data exported to Markdown: {filepath}")
            return filepath
        except Exception as e:
            logger.error(f"Error exporting to Markdown: {e}")
            raise
    
    def export_all(self, data: List[Dict[str, Any]], filename: str = "data") -> Dict[str, Path]:
        """
        Export data to all supported formats
        
        Args:
            data: Data to export
            filename: Output filename base
            
        Returns:
            Dictionary mapping format names to file paths
        """
        results = {}
        
        try:
            results['json'] = self.to_json(data, filename)
            results['csv'] = self.to_csv(data, filename)
            results['excel'] = self.to_excel(data, filename)
            results['html'] = self.to_html(data, filename)
            results['markdown'] = self.to_markdown(data, filename)
            
            logger.info(f"Data exported to all formats")
        except Exception as e:
            logger.error(f"Error exporting to all formats: {e}")
        
        return results


if __name__ == "__main__":
    exporter = DataExporter()
    
    data = [
        {"name": "Item 1", "value": 100},
        {"name": "Item 2", "value": 200},
    ]
    
    exporter.to_json(data)
    exporter.to_csv(data)
    exporter.to_excel(data)
