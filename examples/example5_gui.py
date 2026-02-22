"""
Example 5: Using the GUI Interface
Launch the graphical user interface
"""

import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from gui import main

if __name__ == "__main__":
    print("=" * 60)
    print("Launching Universal Web Scraper GUI")
    print("=" * 60)
    print("\nThe GUI window will open. You can:")
    print("  1. Enter any URL to scrape")
    print("  2. Select extraction type (Text, Links, Images, Tables, Metadata)")
    print("  3. Provide CSS selectors for targeted extraction")
    print("  4. Export results to multiple formats")
    print("  5. Generate beautiful reports\n")
    
    main()
