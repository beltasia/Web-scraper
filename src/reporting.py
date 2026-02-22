"""Beautiful reporting module"""

import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any, Optional
import logging

logger = logging.getLogger(__name__)


class ReportGenerator:
    """Generate beautiful HTML reports for scraping results"""
    
    def __init__(self, title: str = "Web Scraping Report", output_dir: str = "output"):
        """
        Initialize report generator
        
        Args:
            title: Report title
            output_dir: Output directory
        """
        self.title = title
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.data = {}
    
    def add_section(self, name: str, content: Any):
        """Add a section to the report"""
        self.data[name] = content
    
    def add_table(self, name: str, data: List[Dict[str, Any]]):
        """Add table data to report"""
        self.data[name] = {'type': 'table', 'data': data}
    
    def add_statistics(self, stats: Dict[str, Any]):
        """Add statistics section"""
        self.data['Statistics'] = {'type': 'stats', 'data': stats}
    
    def generate(self, filename: str = "report") -> Path:
        """
        Generate HTML report
        
        Args:
            filename: Output filename (without extension)
            
        Returns:
            Path to generated report
        """
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        filepath = self.output_dir / f"{filename}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        
        html = self._build_html(timestamp)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html)
        
        logger.info(f"Report generated: {filepath}")
        return filepath
    
    def _build_html(self, timestamp: str) -> str:
        """Build HTML content"""
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{self.title}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            color: #333;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            overflow: hidden;
        }}
        
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px 20px;
            text-align: center;
        }}
        
        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        
        .header p {{
            font-size: 1em;
            opacity: 0.9;
        }}
        
        .content {{
            padding: 40px;
        }}
        
        .section {{
            margin-bottom: 40px;
        }}
        
        .section h2 {{
            color: #667eea;
            border-bottom: 3px solid #667eea;
            padding-bottom: 10px;
            margin-bottom: 20px;
            font-size: 1.8em;
        }}
        
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        
        .stat-card {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        
        .stat-card .value {{
            font-size: 2em;
            font-weight: bold;
            margin-bottom: 5px;
        }}
        
        .stat-card .label {{
            font-size: 0.9em;
            opacity: 0.9;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }}
        
        table thead {{
            background: #667eea;
            color: white;
        }}
        
        table th {{
            padding: 15px;
            text-align: left;
            font-weight: 600;
        }}
        
        table td {{
            padding: 12px 15px;
            border-bottom: 1px solid #eee;
        }}
        
        table tbody tr:hover {{
            background: #f5f5f5;
        }}
        
        table tbody tr:nth-child(even) {{
            background: #f9f9f9;
        }}
        
        .footer {{
            background: #f5f5f5;
            padding: 20px;
            text-align: center;
            color: #666;
            font-size: 0.9em;
        }}
        
        .status {{
            display: inline-block;
            padding: 5px 10px;
            border-radius: 20px;
            font-size: 0.9em;
            font-weight: 500;
        }}
        
        .status.success {{
            background: #d4edda;
            color: #155724;
        }}
        
        .status.error {{
            background: #f8d7da;
            color: #721c24;
        }}
        
        .status.warning {{
            background: #fff3cd;
            color: #856404;
        }}
        
        .status.info {{
            background: #d1ecf1;
            color: #0c5460;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{self.title}</h1>
            <p>Generated on {timestamp}</p>
        </div>
        
        <div class="content">
            {self._render_sections()}
        </div>
        
        <div class="footer">
            <p>This report was automatically generated by Universal Web Scraper</p>
        </div>
    </div>
</body>
</html>
        """
        return html
    
    def _render_sections(self) -> str:
        """Render all sections"""
        html = ""
        
        for section_name, section_data in self.data.items():
            html += f'<div class="section">\n<h2>{section_name}</h2>\n'
            
            if isinstance(section_data, dict):
                if section_data.get('type') == 'table':
                    html += self._render_table(section_data['data'])
                elif section_data.get('type') == 'stats':
                    html += self._render_stats(section_data['data'])
                else:
                    html += self._render_generic(section_data)
            else:
                html += self._render_generic(section_data)
            
            html += '\n</div>\n'
        
        return html
    
    def _render_table(self, data: List[Dict[str, Any]]) -> str:
        """Render table"""
        if not data:
            return "<p>No data available</p>"
        
        html = "<table><thead><tr>"
        
        # Header
        headers = list(data[0].keys())
        for header in headers:
            html += f"<th>{header}</th>"
        html += "</tr></thead><tbody>"
        
        # Rows
        for row in data:
            html += "<tr>"
            for header in headers:
                value = row.get(header, "")
                html += f"<td>{value}</td>"
            html += "</tr>"
        
        html += "</tbody></table>"
        return html
    
    def _render_stats(self, stats: Dict[str, Any]) -> str:
        """Render statistics"""
        html = '<div class="stats-grid">'
        
        for key, value in stats.items():
            html += f"""
<div class="stat-card">
    <div class="value">{value}</div>
    <div class="label">{key}</div>
</div>
            """
        
        html += '</div>'
        return html
    
    def _render_generic(self, data: Any) -> str:
        """Render generic data"""
        if isinstance(data, (list, dict)):
            return f"<pre>{json.dumps(data, indent=2, ensure_ascii=False)}</pre>"
        return f"<p>{str(data)}</p>"


class SummaryReport:
    """Generate summary statistics from scraping results"""
    
    @staticmethod
    def create_summary(data: List[Dict[str, Any]], title: str = "Scraping Summary") -> Dict[str, Any]:
        """
        Create summary statistics
        
        Args:
            data: Scraped data
            title: Report title
            
        Returns:
            Summary dictionary
        """
        summary = {
            'title': title,
            'total_items': len(data),
            'timestamp': datetime.now().isoformat(),
            'statistics': {}
        }
        
        if data and isinstance(data[0], dict):
            # Analyze fields
            all_fields = set()
            for item in data:
                all_fields.update(item.keys())
            
            summary['statistics']['total_fields'] = len(all_fields)
            summary['statistics']['fields'] = list(all_fields)
            
            # Data completeness
            completeness = {}
            for field in all_fields:
                count = sum(1 for item in data if field in item and item[field])
                completeness[field] = f"{(count/len(data)*100):.1f}%"
            
            summary['statistics']['data_completeness'] = completeness
        
        return summary


if __name__ == "__main__":
    report = ReportGenerator("Test Report")
    report.add_statistics({
        'Total URLs': 10,
        'Successful': 9,
        'Failed': 1,
        'Success Rate': '90%'
    })
    report.add_table("Sample Data", [
        {'URL': 'example.com', 'Status': 'Success', 'Items': 25},
        {'URL': 'test.com', 'Status': 'Failed', 'Items': 0},
    ])
    report.generate()
    print("Report generated successfully!")
