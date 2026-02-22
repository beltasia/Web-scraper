"""
Example 1: Basic Web Scraping
Scrape a website and extract text
"""

import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from scraper import WebScraper
from extractors import DataExtractor
from exporters import DataExporter


def main():
    print("=" * 60)
    print("Example 1: Basic Web Scraping")
    print("=" * 60)
    
    # Initialize scraper
    scraper = WebScraper(rate_limit=1.0, timeout=10)
    
    # Fetch URL
    url = "https://example.com"
    print(f"\nFetching: {url}")
    html = scraper.fetch_url(url)
    
    if html:
        # Extract data
        extractor = DataExtractor(html, url)
        
        # Extract text
        text = extractor.extract_text()
        print(f"\nExtracted text (first 300 chars):\n{text[:300]}...")
        
        # Extract links
        links = extractor.extract_links()
        print(f"\nFound {len(links)} links:")
        for link in links[:5]:
            print(f"  - {link['text']}: {link['url']}")
        
        # Extract metadata
        metadata = extractor.extract_metadata()
        print(f"\nMetadata:")
        for key, value in metadata.items():
            print(f"  {key}: {value[:80]}")
        
        # Export results
        exporter = DataExporter("output")
        links_data = [{"text": l["text"], "url": l["url"]} for l in links]
        
        print("\n" + "=" * 60)
        print("Exporting results...")
        results = exporter.to_json(links_data, "example1_links")
        print(f"Exported to: {results}")
    
    scraper.close()
    print("\nDone!")


if __name__ == "__main__":
    main()
