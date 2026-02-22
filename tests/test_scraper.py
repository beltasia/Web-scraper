"""
Quick Start Guide and Tests
"""

import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

import unittest
from scraper import WebScraper, RateLimiter, RobotsChecker
from extractors import DataExtractor
from exporters import DataExporter
from pagination import PaginationHandler
import tempfile
from pathlib import Path


class TestWebScraper(unittest.TestCase):
    """Test WebScraper functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.scraper = WebScraper(rate_limit=2.0)
    
    def tearDown(self):
        """Clean up"""
        self.scraper.close()
    
    def test_rate_limiter(self):
        """Test rate limiter"""
        limiter = RateLimiter(requests_per_second=2.0)
        self.assertEqual(limiter.min_interval, 0.5)
    
    def test_robots_checker(self):
        """Test robots checker"""
        checker = RobotsChecker()
        # Default allow
        result = checker.is_allowed("https://example.com/test")
        self.assertTrue(result)


class TestDataExtractor(unittest.TestCase):
    """Test DataExtractor functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.html = """
        <html>
            <head>
                <title>Test Page</title>
                <meta name="description" content="Test description">
            </head>
            <body>
                <h1>Test Header</h1>
                <a href="https://example.com">Example</a>
                <img src="test.jpg" alt="Test Image">
                <table>
                    <tr><td>Cell 1</td><td>Cell 2</td></tr>
                </table>
            </body>
        </html>
        """
        self.extractor = DataExtractor(self.html)
    
    def test_extract_text(self):
        """Test text extraction"""
        text = self.extractor.extract_text()
        self.assertIn("Test Header", text)
    
    def test_extract_links(self):
        """Test link extraction"""
        links = self.extractor.extract_links()
        self.assertEqual(len(links), 1)
        self.assertEqual(links[0]['url'], "https://example.com")
    
    def test_extract_images(self):
        """Test image extraction"""
        images = self.extractor.extract_images()
        self.assertEqual(len(images), 1)
        self.assertEqual(images[0]['alt'], "Test Image")
    
    def test_extract_tables(self):
        """Test table extraction"""
        tables = self.extractor.extract_tables()
        self.assertEqual(len(tables), 1)
    
    def test_extract_metadata(self):
        """Test metadata extraction"""
        metadata = self.extractor.extract_metadata()
        self.assertEqual(metadata['title'], "Test Page")


class TestDataExporter(unittest.TestCase):
    """Test DataExporter functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.temp_dir = tempfile.mkdtemp()
        self.exporter = DataExporter(self.temp_dir)
        self.test_data = [
            {"name": "Item 1", "value": 100},
            {"name": "Item 2", "value": 200},
        ]
    
    def test_export_json(self):
        """Test JSON export"""
        path = self.exporter.to_json(self.test_data, "test")
        self.assertTrue(path.exists())
    
    def test_export_csv(self):
        """Test CSV export"""
        path = self.exporter.to_csv(self.test_data, "test")
        self.assertTrue(path.exists())
    
    def test_export_excel(self):
        """Test Excel export"""
        path = self.exporter.to_excel(self.test_data, "test")
        self.assertTrue(path.exists())


class TestPaginationHandler(unittest.TestCase):
    """Test PaginationHandler functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.handler = PaginationHandler("https://example.com/items", max_pages=3)
    
    def test_offset_pagination(self):
        """Test offset-based pagination"""
        urls = self.handler.generate_offset_pages(items_per_page=10)
        self.assertLessEqual(len(urls), 3)
        self.assertIn("offset=", urls[0])
    
    def test_page_pagination(self):
        """Test page number pagination"""
        urls = self.handler.generate_numbered_pages(num_pages=3)
        self.assertEqual(len(urls), 3)
        self.assertIn("page=", urls[0])


def run_basic_example():
    """Run basic scraping example"""
    print("\n" + "="*60)
    print("Running Basic Example")
    print("="*60)
    
    # Create sample HTML
    html = """
    <html>
        <body>
            <h1>Sample Page</h1>
            <a href="https://example.com">Link 1</a>
            <a href="https://test.com">Link 2</a>
            <table>
                <tr><th>Name</th><th>Value</th></tr>
                <tr><td>Item A</td><td>100</td></tr>
                <tr><td>Item B</td><td>200</td></tr>
            </table>
        </body>
    </html>
    """
    
    # Extract data
    extractor = DataExtractor(html)
    
    print("\n1. Extracting Text:")
    text = extractor.extract_text()
    print(f"   {text[:100]}...")
    
    print("\n2. Extracting Links:")
    links = extractor.extract_links()
    for link in links:
        print(f"   - {link['text']}: {link['url']}")
    
    print("\n3. Extracting Tables:")
    tables = extractor.extract_tables()
    if tables:
        print(f"   Found {len(tables)} table(s)")
        for row in tables[0]:
            print(f"   {row}")
    
    print("\n4. Exporting Data:")
    with tempfile.TemporaryDirectory() as tmpdir:
        exporter = DataExporter(tmpdir)
        data = [{"text": l["text"], "url": l["url"]} for l in links]
        
        json_path = exporter.to_json(data, "example")
        csv_path = exporter.to_csv(data, "example")
        
        print(f"   ✓ Exported to JSON: {json_path.name}")
        print(f"   ✓ Exported to CSV: {csv_path.name}")
    
    print("\n" + "="*60)
    print("Example completed successfully!")
    print("="*60)


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "example":
        # Run example
        run_basic_example()
    else:
        # Run tests
        print("Running unit tests...\n")
        unittest.main(argv=[''], verbosity=2, exit=False)
        
        print("\n" + "="*60)
        print("Running basic example...\n")
        run_basic_example()
