"""
Example 2: Pagination Handling
Scrape multiple pages of data
"""

import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from scraper import WebScraper
from extractors import DataExtractor
from pagination import PaginationHandler
from exporters import DataExporter


def main():
    print("=" * 60)
    print("Example 2: Pagination Handling")
    print("=" * 60)
    
    # Initialize components
    base_url = "https://example.com/products"
    scraper = WebScraper(rate_limit=1.0)
    exporter = DataExporter("../output")
    
    # Generate paginated URLs (using page number pagination)
    handler = PaginationHandler(base_url, max_pages=3)
    urls = handler.generate_numbered_pages(num_pages=3)
    
    print(f"\nGenerating {len(urls)} paginated URLs...")
    for i, url in enumerate(urls, 1):
        print(f"  {i}. {url}")
    
    # Fetch all pages
    all_data = []
    for i, url in enumerate(urls, 1):
        print(f"\n[{i}/{len(urls)}] Fetching: {url}")
        html = scraper.fetch_url(url)
        
        if html:
            extractor = DataExtractor(html, url)
            
            # Extract all links
            links = extractor.extract_links()
            all_data.extend(links)
            print(f"  Found {len(links)} links")
        else:
            print(f"  Failed to fetch {url}")
    
    print(f"\nTotal items collected: {len(all_data)}")
    
    # Export all data
    if all_data:
        exporter.to_csv(all_data, "example2_pagination")
        exporter.to_json(all_data, "example2_pagination")
        print("\nData exported to CSV and JSON")
    
    scraper.close()
    print("\nDone!")


if __name__ == "__main__":
    main()
