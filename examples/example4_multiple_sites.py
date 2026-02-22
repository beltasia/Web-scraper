"""
Example 4: Multiple Website Scraping with Rate Limiting
Scrape multiple websites while respecting rate limits and robots.txt
"""

import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from scraper import WebScraper
from extractors import DataExtractor
from exporters import DataExporter
from reporting import ReportGenerator, SummaryReport


def main():
    print("=" * 60)
    print("Example 4: Multiple Website Scraping")
    print("=" * 60)
    
    # List of URLs to scrape
    urls = [
        "https://example.com",
        "https://example.org",
        "https://www.python.org",
    ]
    
    # Initialize scraper with rate limiting
    print("\nInitializing scraper with rate limit: 1 request/second")
    scraper = WebScraper(rate_limit=1.0)
    exporter = DataExporter("../output")
    
    all_results = []
    
    # Scrape each URL
    print("\nScraping URLs...")
    for i, url in enumerate(urls, 1):
        print(f"\n[{i}/{len(urls)}] Scraping: {url}")
        
        html = scraper.fetch_url(url)
        
        result = {
            'url': url,
            'status': 'Success' if html else 'Failed',
            'size': len(html) if html else 0,
        }
        
        if html:
            # Extract data
            extractor = DataExtractor(html, url)
            
            # Get metadata
            metadata = extractor.extract_metadata()
            result['title'] = metadata.get('title', 'N/A')
            result['links_count'] = len(extractor.extract_links())
            result['images_count'] = len(extractor.extract_images())
            result['tables_count'] = len(extractor.extract_tables())
            
            print(f"  ✓ Title: {result['title']}")
            print(f"  ✓ Links: {result['links_count']}")
            print(f"  ✓ Images: {result['images_count']}")
            print(f"  ✓ Tables: {result['tables_count']}")
        else:
            print("  ✗ Failed to fetch")
        
        all_results.append(result)
    
    # Generate report
    print("\n" + "=" * 60)
    print("Generating Report...")
    
    report = ReportGenerator("Web Scraping Report - Multiple Sites")
    
    # Add statistics
    successful = sum(1 for r in all_results if r['status'] == 'Success')
    report.add_statistics({
        'Total URLs': len(urls),
        'Successful': successful,
        'Failed': len(urls) - successful,
        'Success Rate': f"{(successful/len(urls)*100):.1f}%",
        'Total Size': f"{sum(r['size'] for r in all_results)/1024:.2f} KB"
    })
    
    # Add results table
    report.add_table("Scraping Results", all_results)
    
    # Generate HTML report
    report_path = report.generate("example4_report")
    print(f"\n✓ Report generated: {report_path}")
    
    # Export to formats
    print("\nExporting data...")
    exporter.to_csv(all_results, "example4_results")
    exporter.to_json(all_results, "example4_results")
    exporter.to_excel(all_results, "example4_results")
    print("✓ Data exported to CSV, JSON, Excel")
    
    scraper.close()
    print("\nDone!")


if __name__ == "__main__":
    main()
