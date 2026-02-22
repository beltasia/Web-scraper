"""
Example 3: Data Extraction and Export
Extract different types of data and export to multiple formats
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
    print("Example 3: Data Extraction & Export")
    print("=" * 60)
    
    # Sample HTML for demonstration
    html = """
    <html>
        <head>
            <title>Sample Product Page</title>
            <meta name="description" content="Browse our products">
        </head>
        <body>
            <h1>Featured Products</h1>
            
            <table>
                <tr>
                    <th>Product</th>
                    <th>Price</th>
                    <th>Stock</th>
                </tr>
                <tr>
                    <td>Laptop</td>
                    <td>$999</td>
                    <td>5</td>
                </tr>
                <tr>
                    <td>Mouse</td>
                    <td>$29</td>
                    <td>50</td>
                </tr>
                <tr>
                    <td>Keyboard</td>
                    <td>$79</td>
                    <td>20</td>
                </tr>
            </table>
            
            <div class="images">
                <img src="laptop.jpg" alt="Laptop Image">
                <img src="mouse.jpg" alt="Mouse Image">
            </div>
            
            <a href="https://example.com/laptop">Laptop Details</a>
            <a href="https://example.com/mouse">Mouse Details</a>
        </body>
    </html>
    """
    
    print("\nInitializing extractor...")
    extractor = DataExtractor(html, "https://example.com")
    
    # Extract tables
    print("\n1. Extracting Tables...")
    tables = extractor.extract_tables()
    if tables:
        table_data = []
        headers = tables[0][0] if tables[0] else []
        for i, row in enumerate(tables[0][1:]):  # Skip header row
            row_dict = {headers[j]: row[j] for j in range(min(len(headers), len(row)))}
            table_data.append(row_dict)
        
        print(f"   Found table with {len(table_data)} rows:")
        for row in table_data:
            print(f"   {row}")
    
    # Extract links
    print("\n2. Extracting Links...")
    links = extractor.extract_links()
    print(f"   Found {len(links)} links:")
    for link in links:
        print(f"   - {link['text']}: {link['url']}")
    
    # Extract images
    print("\n3. Extracting Images...")
    images = extractor.extract_images()
    print(f"   Found {len(images)} images:")
    for img in images:
        print(f"   - {img['alt']}: {img['url']}")
    
    # Extract metadata
    print("\n4. Extracting Metadata...")
    metadata = extractor.extract_metadata()
    print(f"   {metadata}")
    
    # Export collected data
    print("\n" + "=" * 60)
    print("Exporting data...")
    
    exporter = DataExporter("../output")
    
    # Export table data
    if table_data:
        print("\nExporting table data...")
        exporter.to_csv(table_data, "example3_table")
        exporter.to_json(table_data, "example3_table")
        exporter.to_excel(table_data, "example3_table")
        print("  ✓ Exported to CSV, JSON, Excel")
    
    # Export links
    print("\nExporting links...")
    exporter.to_csv(links, "example3_links")
    exporter.to_json(links, "example3_links")
    print("  ✓ Exported to CSV, JSON")
    
    # Export all data
    all_data = {
        "Products": table_data,
        "Links": links,
        "Metadata": [metadata]
    }
    
    print("\nExporting to Excel (multiple sheets)...")
    exporter.to_excel(all_data, "example3_complete")
    print("  ✓ Exported to Excel")
    
    print("\n" + "=" * 60)
    print("All exports completed!")


if __name__ == "__main__":
    main()
