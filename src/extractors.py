"""Data extraction utilities"""

from bs4 import BeautifulSoup
from typing import List, Dict, Any, Optional, Tuple
import re
from urllib.parse import urljoin
import logging

logger = logging.getLogger(__name__)


class DataExtractor:
    """Extracts specific data from HTML content"""
    
    def __init__(self, html_content: str, base_url: str = ""):
        """
        Initialize extractor
        
        Args:
            html_content: HTML content to extract from
            base_url: Base URL for relative links
        """
        self.html_content = html_content
        self.base_url = base_url
        self.soup = BeautifulSoup(html_content, 'html.parser')
    
    def extract_text(self, selector: Optional[str] = None, clean: bool = True) -> str:
        """
        Extract text from HTML
        
        Args:
            selector: CSS selector (None for all text)
            clean: Remove extra whitespace
            
        Returns:
            Extracted text
        """
        try:
            if selector:
                element = self.soup.select_one(selector)
                if element:
                    text = element.get_text()
                else:
                    return ""
            else:
                text = self.soup.get_text()
            
            if clean:
                text = re.sub(r'\s+', ' ', text).strip()
            
            return text
        except Exception as e:
            logger.error(f"Error extracting text: {e}")
            return ""
    
    def extract_links(self, selector: Optional[str] = None, absolute: bool = True) -> List[Dict[str, str]]:
        """
        Extract links from HTML
        
        Args:
            selector: CSS selector for link container (None for all links)
            absolute: Convert to absolute URLs
            
        Returns:
            List of dicts with 'url' and 'text' keys
        """
        try:
            links = []
            
            if selector:
                elements = self.soup.select(selector)
            else:
                elements = self.soup.find_all('a')
            
            for element in elements:
                href = element.get('href', '')
                if isinstance(href, list):
                    href = href[0] if href else ''
                text = element.get_text(strip=True)
                
                if href:
                    if absolute and self.base_url:
                        href = urljoin(self.base_url, href)
                    
                    links.append({
                        'url': href,
                        'text': text
                    })
            
            logger.info(f"Extracted {len(links)} links")
            return links
        except Exception as e:
            logger.error(f"Error extracting links: {e}")
            return []
    
    def extract_images(self, selector: Optional[str] = None, absolute: bool = True) -> List[Dict[str, str]]:
        """
        Extract image information
        
        Args:
            selector: CSS selector for image container
            absolute: Convert to absolute URLs
            
        Returns:
            List of dicts with 'url', 'alt', and 'title'
        """
        try:
            images = []
            
            if selector:
                elements = self.soup.select(f"{selector} img")
            else:
                elements = self.soup.find_all('img')
            
            for element in elements:
                src = element.get('src', '')
                if isinstance(src, list):
                    src = src[0] if src else ''
                alt = element.get('alt', '')
                title = element.get('title', '')
                
                if src:
                    if absolute and self.base_url:
                        src = urljoin(self.base_url, src)
                    
                    images.append({
                        'url': src,
                        'alt': alt,
                        'title': title
                    })
            
            logger.info(f"Extracted {len(images)} images")
            return images
        except Exception as e:
            logger.error(f"Error extracting images: {e}")
            return []
    
    def extract_tables(self, selector: Optional[str] = None) -> List[List[List[str]]]:
        """
        Extract table data
        
        Args:
            selector: CSS selector for table
            
        Returns:
            List of tables, each containing rows of cells
        """
        try:
            tables = []
            
            if selector:
                table_elements = self.soup.select(selector)
            else:
                table_elements = self.soup.find_all('table')
            
            for table in table_elements:
                rows = []
                for tr in table.find_all('tr'):
                    cells = []
                    for td in tr.find_all(['td', 'th']):
                        text = td.get_text(strip=True)
                        cells.append(text)
                    if cells:
                        rows.append(cells)
                
                if rows:
                    tables.append(rows)
            
            logger.info(f"Extracted {len(tables)} tables")
            return tables
        except Exception as e:
            logger.error(f"Error extracting tables: {e}")
            return []
    
    def extract_by_css_selector(self, selector: str, attribute: Optional[str] = None) -> List[str]:
        """
        Extract elements by CSS selector
        
        Args:
            selector: CSS selector
            attribute: Optional attribute to extract (None for text)
            
        Returns:
            List of extracted values
        """
        try:
            elements = self.soup.select(selector)
            results = []
            
            for element in elements:
                if attribute:
                    value = element.get(attribute, '')
                else:
                    value = element.get_text(strip=True)
                
                if value:
                    results.append(value)
            
            logger.info(f"Extracted {len(results)} elements with selector: {selector}")
            return results
        except Exception as e:
            logger.error(f"Error extracting with selector {selector}: {e}")
            return []
    
    def extract_metadata(self) -> Dict[str, str]:
        """Extract page metadata"""
        try:
            metadata = {}
            
            # Title
            title_tag = self.soup.find('title')
            metadata['title'] = title_tag.get_text() if title_tag else ""
            
            # Meta description
            desc_tag = self.soup.find('meta', attrs={'name': 'description'})
            metadata['description'] = desc_tag.get('content', '') if desc_tag else ""
            
            # Meta keywords
            keywords_tag = self.soup.find('meta', attrs={'name': 'keywords'})
            metadata['keywords'] = keywords_tag.get('content', '') if keywords_tag else ""
            
            # Open Graph tags
            og_tags = self.soup.find_all('meta', attrs={'property': re.compile('^og:')})
            for tag in og_tags:
                prop = tag.get('property', '')
                if isinstance(prop, list):
                    prop = prop[0] if prop else ''
                prop = str(prop).replace('og:', '')
                metadata[f'og_{prop}'] = tag.get('content', '')
            
            logger.info(f"Extracted metadata: {list(metadata.keys())}")
            return metadata
        except Exception as e:
            logger.error(f"Error extracting metadata: {e}")
            return {}
    
    def extract_structured_data(self) -> List[Dict[str, Any]]:
        """Extract JSON-LD structured data"""
        try:
            data = []
            scripts = self.soup.find_all('script', attrs={'type': 'application/ld+json'})
            
            for script in scripts:
                try:
                    import json
                    if script.string:
                        json_data = json.loads(script.string)
                        data.append(json_data)
                except:
                    pass
            
            logger.info(f"Extracted {len(data)} structured data blocks")
            return data
        except Exception as e:
            logger.error(f"Error extracting structured data: {e}")
            return []


if __name__ == "__main__":
    html = """
    <html>
        <head><title>Test</title></head>
        <body>
            <h1>Sample Page</h1>
            <a href="https://example.com">Example Link</a>
            <img src="image.jpg" alt="Sample Image">
            <table>
                <tr><td>Cell 1</td><td>Cell 2</td></tr>
            </table>
        </body>
    </html>
    """
    
    extractor = DataExtractor(html)
    print("Text:", extractor.extract_text())
    print("Links:", extractor.extract_links())
    print("Tables:", extractor.extract_tables())
