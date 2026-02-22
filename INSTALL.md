# Installation and Troubleshooting Guide

## ✅ All Issues Fixed

### Issues Resolved:
1. ✅ Fixed JSON syntax error in `config/settings_template.json`
2. ✅ Updated all Python import paths for proper module resolution
3. ✅ Added Pyright configuration for IDE support
4. ✅ Added .gitignore file for version control
5. ✅ Added .env.example for configuration

---

## 🚀 Getting Started

### Step 1: Install Dependencies
```bash
cd "Web scraper"
pip install -r requirements.txt
```

### Step 2: Run Examples
```bash
# GUI application
python examples/example5_gui.py

# Basic scraping
python examples/example1_basic_scraping.py

# Pagination
python examples/example2_pagination.py

# Data extraction
python examples/example3_extraction_export.py

# Multiple sites
python examples/example4_multiple_sites.py
```

### Step 3: Use Command Line Interface
```bash
# Scrape a website
python main.py scrape https://example.com --type text --export json

# Generate pagination
python main.py paginate https://example.com/products --pages 5

# Launch GUI
python main.py gui
```

---

## 📝 Configuration

1. Copy `.env.example` to `.env`:
```bash
copy .env.example .env
```

2. Customize settings in `.env`:
```env
RATE_LIMIT=1.0
TIMEOUT=10
VERIFY_ROBOTS=true
OUTPUT_DIR=output
```

3. Or edit `config/settings.json` directly:
```json
{
    "rate_limit": 1.0,
    "timeout": 10,
    "verify_robots": true,
    "output_dir": "output"
}
```

---

## 🛠️ Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'requests'"
**Solution:** Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: Import errors in IDE
**Solution:** 
1. Reload VS Code (Ctrl+Shift+P → Developer: Reload Window)
2. Install Pylance extension (recommended)
3. Open workspace root folder correctly

### Issue: Module not found errors
**Solution:**
1. Make sure you're running from project root directory
2. Python 3.8+ is installed
3. Dependencies are installed
4. Path is correctly set in sys.path

### Issue: Permission denied errors
**Solution:**
- On Windows: Run as Administrator if needed
- On Linux/Mac: Check file permissions with `chmod +x`

---

## 📂 Project Structure

```
Web scraper/
├── src/                  # Core modules
├── examples/             # Example scripts
├── tests/                # Test suite
├── config/               # Configuration files
├── output/               # Export results
├── logs/                 # Log files
├── requirements.txt      # Python dependencies
├── main.py              # CLI entry point
├── setup.py             # Setup helper
├── pyrightconfig.json   # Pyright configuration
├── .env.example         # Environment template
├── .gitignore           # Git ignore rules
├── README.md            # Full documentation
├── QUICKSTART.md        # Quick start guide
└── PROJECT_SUMMARY.md   # Project overview
```

---

## ✨ Features

- ✅ Scrape multiple websites
- ✅ Extract text, links, images, tables
- ✅ Handle pagination
- ✅ Export to JSON, CSV, Excel, HTML, Markdown
- ✅ Rate limiting and throttling
- ✅ Robots.txt compliance
- ✅ Beautiful HTML reports
- ✅ GUI interface
- ✅ Error handling and logging
- ✅ Automatic retry logic

---

## 📚 Documentation

- **README.md** - Complete API documentation
- **QUICKSTART.md** - 5-minute quick start
- **PROJECT_SUMMARY.md** - Project overview
- **QUICK_REFERENCE.md** - Code snippets and commands

---

## 🧪 Run Tests

```bash
# Run unit tests
python tests/test_scraper.py

# Run with verbose output
python tests/test_scraper.py -v

# Run basic example
python tests/test_scraper.py example
```

---

## 💡 Quick Examples

### Scrape a Website
```python
from src.scraper import WebScraper
from src.extractors import DataExtractor

scraper = WebScraper()
html = scraper.fetch_url("https://example.com")
extractor = DataExtractor(html)
links = extractor.extract_links()
```

### Export Data
```python
from src.exporters import DataExporter

exporter = DataExporter()
exporter.to_csv(data, "results")
exporter.to_json(data, "results")
```

### Generate Report
```python
from src.reporting import ReportGenerator

report = ReportGenerator("My Report")
report.add_table("Data", data)
report.generate()
```

---

## 🎓 Learning Path

1. Install dependencies: `pip install -r requirements.txt`
2. Read QUICKSTART.md (5 min)
3. Run GUI: `python examples/example5_gui.py` (2 min)
4. Try examples: `python examples/example*.py` (10 min)
5. Build your own scraper!

---

## 📞 Support

**For setup issues:**
→ Check this file (INSTALL.md)

**For API documentation:**
→ See README.md

**For code examples:**
→ Check examples/ folder

**For detailed guides:**
→ See PROJECT_SUMMARY.md

---

## ✅ Verification Checklist

- [ ] Python 3.8+ installed
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] No import errors in IDE
- [ ] Can run examples without errors
- [ ] GUI launches successfully
- [ ] Export files are created in output/

---

**Status:** ✅ Ready to Use | All Issues Fixed

**Version:** 1.0.0 | February 2026
