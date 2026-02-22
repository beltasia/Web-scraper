"""Universal Web Scraper Package"""

__version__ = "1.0.0"
__author__ = "Web Scraper Team"

from .scraper import WebScraper
from .extractors import DataExtractor
from .exporters import DataExporter

__all__ = ["WebScraper", "DataExtractor", "DataExporter"]
