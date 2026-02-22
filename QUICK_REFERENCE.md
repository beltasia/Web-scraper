# Universal Web Scraper - Quick Reference

## 🎯 Quick Commands

### Launch GUI
```bash
python examples/example5_gui.py
```

### Simple Scrape
```bash
python main.py scrape https://example.com --type text --export json
```

### Scrape & Extract Links
```bash
python main.py scrape https://example.com --type links --export csv
```

### Handle Pagination
```bash
python main.py paginate https://example.com/products --pages 5 --scrape-all
```

---

## 📚 Core Code Snippets

### Fetch URL
```python
from src.scraper import WebScraper

scraper = WebScraper(rate_limit=1.0)
html = scraper.fetch_url("https://example.com")
scraper.close()
```

### Extract Text
```python
from src.extractors import DataExtractor

extractor = DataExtractor(html)
text = extractor.extract_text()
```

### Extract Links
```python
links = extractor.extract_links()
# [{'url': 'https://...', 'text': '...'}, ...]
```

### Extract Tables
```python
tables = extractor.extract_tables()
# List of table rows
```

### Extract Images
```python
images = extractor.extract_images()
# [{'url': '...', 'alt': '...', 'title': '...'}, ...]
```

### Extract by CSS Selector
```python
elements = extractor.extract_by_css_selector(".product-name")
```

### Export to CSV
```python
from src.exporters import DataExporter

exporter = DataExporter()
exporter.to_csv(data, "results")
```

### Export to Excel
```python
exporter.to_excel(data, "results")
```

### Export to JSON
```python
exporter.to_json(data, "results")
```

### Export All Formats
```python
results = exporter.export_all(data, "results")
# Exports to JSON, CSV, Excel, HTML, Markdown
```

### Generate Paginated URLs
```python
from src.pagination import PaginationHandler

handler = PaginationHandler("https://example.com/items")

# Page number pagination
urls = handler.generate_numbered_pages(num_pages=5)

# Offset pagination
urls = handler.generate_offset_pages(items_per_page=20)
```

### Generate Report
```python
from src.reporting import ReportGenerator

report = ReportGenerator("My Report")
report.add_statistics({'Total': 100, 'Success': '95%'})
report.add_table("Results", data)
report.generate("my_report")
```

---

## 🎯 Extraction Types

| Type | Method | Returns |
|------|--------|---------|
| Text | `extract_text()` | String |
| Links | `extract_links()` | List of dicts |
| Images | `extract_images()` | List of dicts |
| Tables | `extract_tables()` | List of lists |
| Metadata | `extract_metadata()` | Dict |
| Structured | `extract_structured_data()` | List of dicts |
| CSS Selector | `extract_by_css_selector()` | List of values |

---

## 📤 Export Formats

| Format | Method | Output |
|--------|--------|--------|
| JSON | `to_json()` | .json |
| CSV | `to_csv()` | .csv |
| Excel | `to_excel()` | .xlsx |
| HTML | `to_html()` | .html |
| Markdown | `to_markdown()` | .md |
| All | `export_all()` | All above |

---

## ⚙️ Configuration

```python
from src.scraper import WebScraper

# Rate limiting (requests per second)
scraper = WebScraper(rate_limit=1.0)

# Timeout (seconds)
scraper = WebScraper(timeout=10)

# Disable robots.txt check
scraper.fetch_url(url, verify_robots=False)
```

---

## 🔍 CSS Selector Examples

```python
# By class
".product-name"

# By ID
"#main-content"

# By attribute
"a[href*='example']"

# Nested
".container .product"

# Pseudo-selector
"tr:nth-child(odd)"

# Multiple
".card, .product"
```

---

## 📊 Example Workflows

### Complete Scraping Workflow
```python
from src.scraper import WebScraper
from src.extractors import DataExtractor
from src.exporters import DataExporter

# 1. Scrape
scraper = WebScraper()
html = scraper.fetch_url("https://example.com")

# 2. Extract
extractor = DataExtractor(html)
data = extractor.extract_links()

# 3. Export
exporter = DataExporter()
exporter.to_csv(data, "links")
```

### Multi-Page Scraping
```python
from src.pagination import PaginationHandler

handler = PaginationHandler("https://example.com/items")
urls = handler.generate_numbered_pages(10)

all_data = []
for url in urls:
    html = scraper.fetch_url(url)
    extractor = DataExtractor(html)
    all_data.extend(extractor.extract_links())

exporter.to_csv(all_data, "all_links")
```

### Generate Report
```python
from src.reporting import ReportGenerator

report = ReportGenerator("Scraping Results")
report.add_statistics({
    'Total URLs': 10,
    'Success Rate': '90%'
})
report.add_table("Results", data)
report.generate()
```

---

## 🛠️ Troubleshooting

| Problem | Solution |
|---------|----------|
| No data extracted | Check CSS selector in browser DevTools |
| Connection timeout | Increase timeout: `WebScraper(timeout=20)` |
| Rate limit errors | Reduce rate: `WebScraper(rate_limit=0.5)` |
| ModuleNotFoundError | Run: `pip install -r requirements.txt` |
| 403 Forbidden | Try disabling robots.txt check temporarily |
| Empty result | Check HTML structure hasn't changed |

---

## 📁 File Locations

```
Web scraper/
├── GUI entry:              examples/example5_gui.py
├── Main CLI:               main.py
├── Core modules:           src/
├── Examples:               examples/
├── Tests:                  tests/test_scraper.py
├── Output files:           output/
├── Documentation:          README.md, QUICKSTART.md
└── Configuration:          config/
```

---

## 🎓 Learning Path

1. **Read**: QUICKSTART.md (5 min)
2. **Run**: `python examples/example5_gui.py` (2 min)
3. **Try**: `python examples/example1_basic_scraping.py` (5 min)
4. **Explore**: Other examples (10 min)
5. **Build**: Your own scraper!

---

## 💡 Pro Tips

💡 **Use variables for URLs**
```python
urls = ["https://site1.com", "https://site2.com"]
for url in urls:
    html = scraper.fetch_url(url)
```

💡 **Check before scraping**
```python
if scraper.robots_checker.is_allowed(url):
    html = scraper.fetch_url(url)
```

💡 **Combine extractions**
```python
extractor = DataExtractor(html)
links = extractor.extract_links()
tables = extractor.extract_tables()
all_data = {'links': links, 'tables': tables}
```

💡 **Export multiple formats**
```python
paths = exporter.export_all(data, "results")
# Creates JSON, CSV, Excel, HTML, Markdown
```

💡 **Add metadata to exports**
```python
data_with_meta = [
    {'url': url, 'timestamp': datetime.now(), **item}
    for item in data
]
```

---

## 📞 Quick Help

**For setup issues:**
→ See QUICKSTART.md

**For API documentation:**
→ See README.md

**For code examples:**
→ See examples/ folder

**For detailed guides:**
→ See PROJECT_SUMMARY.md

**For running tests:**
```bash
python tests/test_scraper.py
```

---

## ✅ Feature Checklist

- ✅ Scrape websites
- ✅ Extract text, links, images, tables
- ✅ Handle pagination
- ✅ Export to 5 formats
- ✅ Rate limiting
- ✅ Robots.txt compliance
- ✅ Beautiful reports
- ✅ GUI interface
- ✅ Error handling
- ✅ Retry strategy
- ✅ Connection pooling
- ✅ Comprehensive logging

---

**Version 1.0 | February 2026 | Production Ready** ✅

For more details, see: [README.md](README.md)
