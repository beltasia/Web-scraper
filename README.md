# Universal Web Scraper

A comprehensive Python web scraping framework with multiple features for extracting, processing, and exporting data from websites.

## Features

### ✅ Core Features
- **Multiple Website Scraping**: Scrape multiple websites efficiently
- **Flexible Data Extraction**: Extract text, links, images, tables, and metadata
- **Pagination Support**: Handle offset-based, page-number, and cursor pagination
- **Export to Multiple Formats**: CSV, JSON, Excel, HTML, Markdown
- **Rate Limiting**: Configurable rate limiting to respect server resources
- **Robots.txt Compliance**: Automatic checking of robots.txt before scraping
- **Beautiful Reporting**: Generate attractive HTML reports of scraping results
- **GUI Interface**: User-friendly graphical interface using Tkinter

### 🔒 Technical Features
- Automatic retry with exponential backoff
- Session management and connection pooling
- Timeout configuration
- User-Agent customization
- Structured data extraction
- Error handling and logging

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. Navigate to the project directory:
```bash
cd "Web scraper"
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Project Structure

```
Web scraper/
├── src/
│   ├── __init__.py              # Package initialization
│   ├── scraper.py               # Main scraper with rate limiting
│   ├── extractors.py            # Data extraction utilities
│   ├── exporters.py             # Export to various formats
│   ├── pagination.py            # Pagination handling
│   ├── reporting.py             # Report generation
│   ├── gui.py                   # GUI interface
│   └── config.py                # Configuration management
├── examples/
│   ├── example1_basic_scraping.py       # Basic scraping example
│   ├── example2_pagination.py           # Pagination example
│   ├── example3_extraction_export.py    # Data extraction example
│   ├── example4_multiple_sites.py       # Multiple sites example
│   └── example5_gui.py                  # GUI example
├── output/                      # Export results directory
├── config/                      # Configuration files
├── tests/                       # Test files
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## Quick Start

### 1. Basic Scraping (Command Line)

```python
from src.scraper import WebScraper
from src.extractors import DataExtractor

# Create scraper
scraper = WebScraper(rate_limit=1.0)

# Fetch URL
html = scraper.fetch_url("https://example.com")

# Extract data
extractor = DataExtractor(html)
links = extractor.extract_links()
tables = extractor.extract_tables()

scraper.close()
```

### 2. Using the GUI

```bash
python examples/example5_gui.py
```

The GUI provides an easy interface for:
- Entering URLs
- Selecting extraction types
- Specifying CSS selectors
- Exporting data
- Generating reports

### 3. Running Examples

```bash
# Basic scraping
python examples/example1_basic_scraping.py

# Pagination
python examples/example2_pagination.py

# Extraction and export
python examples/example3_extraction_export.py

# Multiple sites
python examples/example4_multiple_sites.py
```

## Usage Examples

### Extract Links

```python
from src.extractors import DataExtractor

extractor = DataExtractor(html_content)
links = extractor.extract_links()
# Returns: [{'url': 'https://...', 'text': '...'}, ...]
```

### Extract Tables

```python
tables = extractor.extract_tables()
# Returns: List of tables with rows and cells
```

### Extract by CSS Selector

```python
elements = extractor.extract_by_css_selector("div.product-name")
# Returns: List of extracted text/attributes
```

### Handle Pagination

```python
from src.pagination import PaginationHandler

handler = PaginationHandler("https://example.com/products", max_pages=5)

# Page number pagination
urls = handler.generate_numbered_pages(num_pages=5)

# Offset pagination
urls = handler.generate_offset_pages(items_per_page=20)
```

### Export Data

```python
from src.exporters import DataExporter

exporter = DataExporter("output")

# Export to different formats
exporter.to_json(data, "results")
exporter.to_csv(data, "results")
exporter.to_excel(data, "results")
exporter.to_html(data, "results")

# Export all formats at once
results = exporter.export_all(data, "results")
```

### Generate Reports

```python
from src.reporting import ReportGenerator

report = ReportGenerator("My Report")
report.add_statistics({
    'Total Items': 100,
    'Success Rate': '95%'
})
report.add_table("Results", data)
report.generate("my_report")
```

## Configuration

Create `config/settings.json` for custom configuration:

```json
{
    "rate_limit": 1.0,
    "timeout": 10,
    "verify_robots": true,
    "output_dir": "output",
    "max_retries": 3,
    "user_agent": "Mozilla/5.0 ..."
}
```

## API Reference

### WebScraper

```python
WebScraper(rate_limit=1.0, timeout=10)
```

**Methods:**
- `fetch_url(url, verify_robots=True)` - Fetch single URL
- `fetch_multiple_urls(urls, verify_robots=True)` - Fetch multiple URLs
- `close()` - Close session

### DataExtractor

```python
DataExtractor(html_content, base_url="")
```

**Methods:**
- `extract_text(selector=None, clean=True)` - Extract text
- `extract_links(selector=None, absolute=True)` - Extract links
- `extract_images(selector=None, absolute=True)` - Extract images
- `extract_tables(selector=None)` - Extract tables
- `extract_by_css_selector(selector, attribute=None)` - Extract by CSS selector
- `extract_metadata()` - Extract page metadata
- `extract_structured_data()` - Extract JSON-LD data

### DataExporter

```python
DataExporter(output_dir="output")
```

**Methods:**
- `to_json(data, filename)` - Export to JSON
- `to_csv(data, filename)` - Export to CSV
- `to_excel(data, filename)` - Export to Excel
- `to_html(data, filename)` - Export to HTML
- `to_markdown(data, filename)` - Export to Markdown
- `export_all(data, filename)` - Export to all formats

### PaginationHandler

```python
PaginationHandler(base_url, max_pages=None)
```

**Methods:**
- `generate_offset_pages(items_per_page)` - Generate offset-based URLs
- `generate_numbered_pages(num_pages)` - Generate page-number URLs
- `generate_dynamic_pages(extractor_func)` - Follow next links

## Advanced Features

### Rate Limiting

The scraper automatically implements rate limiting to be respectful to servers:

```python
# 2 requests per second
scraper = WebScraper(rate_limit=2.0)
```

### Robots.txt Compliance

Automatically checks robots.txt before scraping:

```python
# Enable (default)
html = scraper.fetch_url(url, verify_robots=True)

# Disable for local testing
html = scraper.fetch_url(url, verify_robots=False)
```

### Retry Strategy

Automatic retries with exponential backoff for failed requests:
- 3 attempts by default
- Handles 429, 500, 502, 503, 504 status codes
- 1 second backoff factor

### Custom CSS Selectors

Target specific elements:

```python
# Extract product names
products = extractor.extract_by_css_selector(".product-name")

# Extract prices from span
prices = extractor.extract_by_css_selector(".price", attribute="data-value")
```

## Error Handling

All major operations include error handling and logging:

```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Will log errors automatically
html = scraper.fetch_url("invalid-url")
```

## Common Use Cases

### E-commerce Price Monitoring

```python
# Scrape product data
extractor.extract_tables("table.product-list")
exporter.to_csv(products, "prices")
```

### Content Aggregation

```python
# Scrape multiple news sites
for url in news_urls:
    html = scraper.fetch_url(url)
    articles = extractor.extract_by_css_selector("article.post")
```

### Research Data Collection

```python
# Paginate through results
handler = PaginationHandler(base_url, max_pages=10)
urls = handler.generate_numbered_pages(10)

# Scrape all pages
for url in urls:
    html = scraper.fetch_url(url)
    # Extract and process data
```

## Best Practices

1. **Always respect rate limits and robots.txt**
2. **Use appropriate User-Agent headers**
3. **Handle errors gracefully**
4. **Cache results to avoid repeated requests**
5. **Test on small datasets first**
6. **Use CSS selectors specific to your target site**
7. **Set appropriate timeouts**
8. **Log important operations**

## Troubleshooting

### "Connection timeout"
- Increase timeout: `WebScraper(timeout=20)`
- Check internet connection
- Website might be down

### "403 Forbidden"
- Site might block non-browser requests
- Try different User-Agent
- Check robots.txt compliance

### "No data extracted"
- Check CSS selectors
- Verify HTML structure hasn't changed
- Use browser developer tools to inspect elements

## Performance Tips

1. **Parallel Processing**: Use ThreadPoolExecutor for multiple URLs
2. **Connection Pooling**: Sessions reuse connections automatically
3. **Caching**: Cache HTML to avoid repeated requests
4. **Selective Parsing**: Only extract needed data

## Dependencies

- **requests**: HTTP requests
- **beautifulsoup4**: HTML parsing
- **pandas**: Data handling
- **openpyxl**: Excel support
- **lxml**: XML/HTML processing

## License

MIT License - Feel free to use this project for personal and commercial purposes.

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Support

For issues and questions:
1. Check the examples directory
2. Review the API documentation
3. Check error messages and logs
4. Test with simpler cases first

## Future Enhancements

- [ ] JavaScript rendering support (Selenium/Playwright)
- [ ] Proxy support
- [ ] Headless browser automation
- [ ] Database export
- [ ] Scheduled scraping
- [ ] Data validation
- [ ] Advanced filtering
- [ ] Multi-language support

---

**Created**: February 2026

**Status**: ✅ Production Ready

**Version**: 1.0.0
