"""
Main entry point for the Web Scraper
"""

import sys
import argparse
from pathlib import Path

# Add src to path for module imports
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root / 'src'))

from scraper import WebScraper
from extractors import DataExtractor
from exporters import DataExporter
from pagination import PaginationHandler
from reporting import ReportGenerator
from gui import main as gui_main


def scrape_command(args):
    """Execute scrape command"""
    scraper = WebScraper(rate_limit=args.rate_limit)
    
    print(f"Scraping: {args.url}")
    html = scraper.fetch_url(args.url)
    
    if not html:
        print("Failed to fetch URL")
        return
    
    extractor = DataExtractor(html, args.url)
    
    # Extract based on type
    if args.type == "text":
        data = {"content": extractor.extract_text()}
        print(f"\nExtracted text:\n{data['content'][:500]}...")
        data_list = [data]
    
    elif args.type == "links":
        data_list = extractor.extract_links()
        print(f"\nFound {len(data_list)} links:")
        for link in data_list[:10]:
            print(f"  - {link['text']}: {link['url']}")
    
    elif args.type == "images":
        data_list = extractor.extract_images()
        print(f"\nFound {len(data_list)} images:")
        for img in data_list[:10]:
            print(f"  - {img['alt']}: {img['url']}")
    
    elif args.type == "tables":
        tables = extractor.extract_tables()
        print(f"\nFound {len(tables)} tables")
        data_list = [{"table": str(t)} for t in tables]
    
    else:  # metadata
        data_list = [extractor.extract_metadata()]
        print(f"\nMetadata: {data_list[0]}")
    
    # Export
    if args.export:
        exporter = DataExporter("output")
        print(f"\nExporting to {args.export}...")
        
        if args.export == "json":
            path = exporter.to_json(data_list, "result")
        elif args.export == "csv":
            path = exporter.to_csv(data_list, "result")
        elif args.export == "excel":
            path = exporter.to_excel(data_list, "result")
        else:
            path = exporter.to_json(data_list, "result")
        
        print(f"Exported to: {path}")
    
    scraper.close()


def paginate_command(args):
    """Execute pagination command"""
    handler = PaginationHandler(args.url, max_pages=args.pages)
    
    if args.method == "offset":
        urls = handler.generate_offset_pages(items_per_page=args.per_page)
    elif args.method == "page":
        urls = handler.generate_numbered_pages(num_pages=args.pages)
    else:
        urls = [args.url]
    
    print(f"Generated {len(urls)} URLs:")
    for i, url in enumerate(urls, 1):
        print(f"  {i}. {url}")
    
    # Optionally scrape all URLs
    if args.scrape_all:
        scraper = WebScraper(rate_limit=args.rate_limit)
        results = []
        
        for url in urls:
            print(f"\nScraping: {url}")
            html = scraper.fetch_url(url)
            if html:
                results.append({
                    'url': url,
                    'size': len(html),
                    'status': 'Success'
                })
            else:
                results.append({
                    'url': url,
                    'size': 0,
                    'status': 'Failed'
                })
        
        exporter = DataExporter("output")
        exporter.to_csv(results, "pagination_results")
        print(f"\nResults exported")
        scraper.close()


def gui_command(args):
    """Launch GUI"""
    print("Launching GUI...")
    gui_main()


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Universal Web Scraper",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s scrape https://example.com --type text --export json
  %(prog)s paginate https://example.com/products --pages 5 --scrape-all
  %(prog)s gui
        """
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Command to run")
    
    # Scrape command
    scrape_parser = subparsers.add_parser("scrape", help="Scrape a URL")
    scrape_parser.add_argument("url", help="URL to scrape")
    scrape_parser.add_argument(
        "--type", 
        choices=["text", "links", "images", "tables", "metadata"],
        default="text",
        help="Type of data to extract"
    )
    scrape_parser.add_argument(
        "--export",
        choices=["json", "csv", "excel"],
        help="Export format"
    )
    scrape_parser.add_argument(
        "--rate-limit",
        type=float,
        default=1.0,
        help="Requests per second"
    )
    scrape_parser.set_defaults(func=scrape_command)
    
    # Paginate command
    paginate_parser = subparsers.add_parser("paginate", help="Generate paginated URLs")
    paginate_parser.add_argument("url", help="Base URL")
    paginate_parser.add_argument(
        "--method",
        choices=["offset", "page"],
        default="page",
        help="Pagination method"
    )
    paginate_parser.add_argument(
        "--pages",
        type=int,
        default=5,
        help="Number of pages"
    )
    paginate_parser.add_argument(
        "--per-page",
        type=int,
        default=10,
        help="Items per page (for offset)"
    )
    paginate_parser.add_argument(
        "--scrape-all",
        action="store_true",
        help="Scrape all generated URLs"
    )
    paginate_parser.add_argument(
        "--rate-limit",
        type=float,
        default=1.0,
        help="Requests per second"
    )
    paginate_parser.set_defaults(func=paginate_command)
    
    # GUI command
    gui_parser = subparsers.add_parser("gui", help="Launch GUI interface")
    gui_parser.set_defaults(func=gui_command)
    
    args = parser.parse_args()
    
    if hasattr(args, 'func'):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
