# Quick Start Guide

## Installation (5 minutes)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Verify Installation
```bash
python tests/test_scraper.py
```

## First Scrape (2 minutes)

### Option A: Using the GUI (Easiest)
```bash
python examples/example5_gui.py
```

1. Enter any URL (e.g., https://example.com)
2. Select extraction type from dropdown
3. Click "Scrape"
4. Click "Export" to save results
5. Click "Generate Report" for HTML report

### Option B: Using Command Line

**Scrape and extract text:**
```bash
python main.py scrape https://example.com --type text --export json
```

**Scrape and extract links:**
```bash
python main.py scrape https://example.com --type links --export csv
```

**Generate paginated URLs:**
```bash
python main.py paginate https://example.com/products --pages 5 --scrape-all
```

## Common Tasks

### 1. Extract Links from a Website
```python
from src.scraper import WebScraper
from src.extractors import DataExtractor

scraper = WebScraper()
html = scraper.fetch_url("https://example.com")
extractor = DataExtractor(html)
links = extractor.extract_links()
for link in links:
    print(f"{link['text']}: {link['url']}")
```

### 2. Extract Product Prices (Tables)
```python
from src.extractors import DataExtractor
from src.exporters import DataExporter

extractor = DataExtractor(html, "https://shop.com")
tables = extractor.extract_tables("table.products")  # CSS selector
exporter = DataExporter()
exporter.to_csv(tables, "products")
```

### 3. Scrape Multiple Pages
```python
from src.pagination import PaginationHandler
from src.scraper import WebScraper

handler = PaginationHandler("https://example.com/items")
urls = handler.generate_numbered_pages(num_pages=5)

scraper = WebScraper()
for url in urls:
    html = scraper.fetch_url(url)
    # Process each page
```

### 4. Export to Multiple Formats
```python
exporter = DataExporter()

# Export to all formats
results = exporter.export_all(data, "mydata")
# Creates: mydata_*.json, mydata_*.csv, mydata_*.xlsx, etc.
```

### 5. Generate Beautiful Report
```python
from src.reporting import ReportGenerator

report = ReportGenerator("My Report")
report.add_statistics({
    'Total Items': 100,
    'Success Rate': '95%'
})
report.add_table("Results", my_data)
report.generate("myreport")

# Opens: output/myreport_YYYYMMDD_HHMMSS.html
```

## Examples Walkthrough

### Example 1: Basic Scraping
```bash
python examples/example1_basic_scraping.py
# Demonstrates: fetch URL, extract text/links/metadata, export
```

### Example 2: Pagination
```bash
python examples/example2_pagination.py
# Demonstrates: handle pagination, scrape multiple pages
```

### Example 3: Data Extraction
```bash
python examples/example3_extraction_export.py
# Demonstrates: extract different data types, export formats
```

### Example 4: Multiple Sites
```bash
python examples/example4_multiple_sites.py
# Demonstrates: scrape multiple sites, generate report
```

## Troubleshooting

### Problem: ModuleNotFoundError
**Solution:** Make sure you're in the project root directory and dependencies are installed:
```bash
cd "Web scraper"
pip install -r requirements.txt
```

### Problem: Connection timeout
**Solution:** Increase timeout:
```python
scraper = WebScraper(timeout=20)
```

### Problem: No data extracted
**Solution:** Check your CSS selector using browser dev tools (F12)

### Problem: Rate limit errors
**Solution:** Reduce rate limit:
```python
scraper = WebScraper(rate_limit=0.5)  # Half request per second
```

## Next Steps

1. ✅ Run the GUI: `python examples/example5_gui.py`
2. ✅ Try an example: `python examples/example1_basic_scraping.py`
3. ✅ Read the full README: [README.md](README.md)
4. ✅ Check the API docs in code comments
5. ✅ Customize for your use case

## Tips & Tricks

### Use CSS Selectors
Browser DevTools (F12) help find selectors:
- Press F12 → Elements/Inspector
- Right-click element → Inspect
- Copy selector from HTML

### Rate Limiting
Always use rate limiting to be respectful:
```python
scraper = WebScraper(rate_limit=1.0)  # 1 request per second
```

### Error Handling
Check logs for detailed errors:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Cache HTML
Avoid re-scraping the same URL:
```python
# Save HTML
with open("cache.html", "w") as f:
    f.write(html)

# Use cached HTML
with open("cache.html") as f:
    html = f.read()
extractor = DataExtractor(html)
```

## Project Structure
- `src/` - Core modules (scraper, extractors, exporters, etc.)
- `examples/` - Example scripts
- `output/` - Exported data and reports
- `config/` - Configuration files
- `tests/` - Test suite

## Support
For issues:
1. Check examples in `examples/` folder
2. Review function docstrings in source code
3. Check error messages in logs
4. Run tests: `python tests/test_scraper.py`

---

**Ready to scrape? Start with:** `python examples/example5_gui.py`
