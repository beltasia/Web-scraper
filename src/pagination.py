"""Pagination handling module"""

from typing import List, Optional, Callable
from urllib.parse import urljoin, parse_qs, urlencode, urlparse, urlunparse
import logging

logger = logging.getLogger(__name__)


class PaginationHandler:
    """Handles pagination for web scraping"""
    
    def __init__(self, base_url: str, max_pages: Optional[int] = None):
        """
        Initialize pagination handler
        
        Args:
            base_url: Starting URL
            max_pages: Maximum number of pages to scrape (None for unlimited)
        """
        self.base_url = base_url
        self.max_pages = max_pages
        self.current_page = 1
        self.visited_urls = set()
    
    def get_next_page_url_offset(self, page: int, param: str = "offset", 
                                 items_per_page: int = 10) -> str:
        """
        Generate next page URL using offset pagination
        
        Args:
            page: Page number
            param: URL parameter name for offset
            items_per_page: Items per page
            
        Returns:
            URL with pagination parameter
        """
        offset = (page - 1) * items_per_page
        return self._add_or_update_param(self.base_url, param, str(offset))
    
    def get_next_page_url_number(self, page: int, param: str = "page") -> str:
        """
        Generate next page URL using page number pagination
        
        Args:
            page: Page number
            param: URL parameter name for page
            
        Returns:
            URL with pagination parameter
        """
        return self._add_or_update_param(self.base_url, param, str(page))
    
    def get_next_page_url_cursor(self, cursor: str, param: str = "cursor") -> str:
        """
        Generate next page URL using cursor-based pagination
        
        Args:
            cursor: Cursor value
            param: URL parameter name for cursor
            
        Returns:
            URL with pagination parameter
        """
        return self._add_or_update_param(self.base_url, param, cursor)
    
    def generate_offset_pages(self, items_per_page: int = 10) -> List[str]:
        """
        Generate list of URLs for offset-based pagination
        
        Args:
            items_per_page: Items per page
            
        Returns:
            List of paginated URLs
        """
        urls = []
        page = 1
        
        while True:
            if self.max_pages and page > self.max_pages:
                break
            
            url = self.get_next_page_url_offset(page, items_per_page=items_per_page)
            if url in self.visited_urls:
                break
            
            urls.append(url)
            self.visited_urls.add(url)
            page += 1
        
        logger.info(f"Generated {len(urls)} paginated URLs (offset method)")
        return urls
    
    def generate_numbered_pages(self, num_pages: int) -> List[str]:
        """
        Generate list of URLs for page number pagination
        
        Args:
            num_pages: Number of pages to generate
            
        Returns:
            List of paginated URLs
        """
        urls = []
        
        for page in range(1, num_pages + 1):
            if self.max_pages and page > self.max_pages:
                break
            
            url = self.get_next_page_url_number(page)
            if url in self.visited_urls:
                break
            
            urls.append(url)
            self.visited_urls.add(url)
        
        logger.info(f"Generated {len(urls)} paginated URLs (page number method)")
        return urls
    
    def generate_dynamic_pages(self, extractor_func: Callable, 
                              max_iterations: int = 100) -> List[str]:
        """
        Generate URLs dynamically by following next page links
        
        Args:
            extractor_func: Function that takes HTML and returns next page URL (or None)
            max_iterations: Maximum iterations to prevent infinite loops
            
        Returns:
            List of paginated URLs
        """
        urls = [self.base_url]
        current_url = self.base_url
        self.visited_urls.add(current_url)
        
        iteration = 0
        while iteration < max_iterations:
            if self.max_pages and len(urls) >= self.max_pages:
                break
            
            next_url = extractor_func(current_url)
            
            if not next_url or next_url in self.visited_urls:
                break
            
            urls.append(next_url)
            self.visited_urls.add(next_url)
            current_url = next_url
            iteration += 1
        
        logger.info(f"Generated {len(urls)} URLs via dynamic pagination")
        return urls
    
    def _add_or_update_param(self, url: str, param: str, value: str) -> str:
        """Add or update URL parameter"""
        parsed = urlparse(url)
        params = parse_qs(parsed.query, keep_blank_values=True)
        
        # Update parameter
        params[param] = [value]
        
        # Rebuild query string
        new_query = urlencode(params, doseq=True)
        
        # Rebuild URL
        new_parsed = parsed._replace(query=new_query)
        return urlunparse(new_parsed)
    
    def reset(self):
        """Reset pagination state"""
        self.current_page = 1
        self.visited_urls.clear()


class DynamicPaginationExtractor:
    """Extract next page URLs from HTML content"""
    
    @staticmethod
    def extract_next_link(soup, selector: str) -> Optional[str]:
        """
        Extract next page link from HTML
        
        Args:
            soup: BeautifulSoup object
            selector: CSS selector for next link
            
        Returns:
            Next page URL or None
        """
        try:
            next_link = soup.select_one(selector)
            if next_link:
                href = next_link.get('href')
                return href
        except Exception as e:
            logger.error(f"Error extracting next link: {e}")
        
        return None


if __name__ == "__main__":
    handler = PaginationHandler("https://example.com/products", max_pages=5)
    
    # Offset-based pagination
    offset_urls = handler.generate_offset_pages(items_per_page=20)
    print("Offset URLs:", offset_urls[:3])
    
    # Page number pagination
    handler.reset()
    page_urls = handler.generate_numbered_pages(num_pages=5)
    print("Page URLs:", page_urls[:3])
