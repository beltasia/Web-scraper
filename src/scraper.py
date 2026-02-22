"""Main Web Scraper Module"""

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import time
from urllib.robotparser import RobotFileParser
from urllib.parse import urljoin, urlparse
import logging
from typing import Optional, List, Dict, Any
from datetime import datetime, timedelta

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class RateLimiter:
    """Handles rate limiting for web requests"""
    
    def __init__(self, requests_per_second: float = 1.0):
        self.requests_per_second = requests_per_second
        self.min_interval = 1.0 / requests_per_second
        self.last_request_time = 0
    
    def wait_if_needed(self):
        """Wait if necessary to respect rate limit"""
        elapsed = time.time() - self.last_request_time
        if elapsed < self.min_interval:
            time.sleep(self.min_interval - elapsed)
        self.last_request_time = time.time()


class RobotsChecker:
    """Checks if URL is allowed by robots.txt"""
    
    def __init__(self):
        self.cache = {}
        self.cache_expiry = timedelta(hours=1)
    
    def is_allowed(self, url: str, user_agent: str = "*") -> bool:
        """Check if URL is allowed by robots.txt"""
        try:
            domain = urlparse(url).netloc
            
            # Check cache
            if domain in self.cache:
                cached_data, expiry = self.cache[domain]
                if datetime.now() < expiry:
                    return cached_data.can_fetch(user_agent, url)
            
            # Fetch and cache robots.txt
            robot_parser = RobotFileParser()
            robots_url = f"{urlparse(url).scheme}://{domain}/robots.txt"
            robot_parser.set_url(robots_url)
            
            try:
                robot_parser.read()
                allowed = robot_parser.can_fetch(user_agent, url)
                self.cache[domain] = (robot_parser, datetime.now() + self.cache_expiry)
                return allowed
            except:
                # If robots.txt doesn't exist, allow by default
                logger.warning(f"Could not fetch robots.txt for {domain}, allowing by default")
                return True
                
        except Exception as e:
            logger.error(f"Error checking robots.txt for {url}: {e}")
            return True


class WebScraper:
    """Main web scraper class"""
    
    def __init__(self, rate_limit: float = 1.0, timeout: int = 10):
        """
        Initialize web scraper
        
        Args:
            rate_limit: Requests per second (default: 1)
            timeout: Request timeout in seconds (default: 10)
        """
        self.session = self._create_session()
        self.rate_limiter = RateLimiter(rate_limit)
        self.robots_checker = RobotsChecker()
        self.timeout = timeout
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        logger.info(f"WebScraper initialized with rate limit: {rate_limit} req/s")
    
    def _create_session(self) -> requests.Session:
        """Create a requests session with retries"""
        session = requests.Session()
        
        # Configure retries
        retry_strategy = Retry(
            total=3,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "OPTIONS"],
            backoff_factor=1
        )
        
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        
        return session
    
    def fetch_url(self, url: str, verify_robots: bool = True) -> Optional[str]:
        """
        Fetch URL content with rate limiting and robots.txt compliance
        
        Args:
            url: URL to fetch
            verify_robots: Check robots.txt before fetching
            
        Returns:
            HTML content or None if failed
        """
        try:
            # Check robots.txt
            if verify_robots and not self.robots_checker.is_allowed(url):
                logger.warning(f"URL blocked by robots.txt: {url}")
                return None
            
            # Rate limiting
            self.rate_limiter.wait_if_needed()
            
            # Fetch URL
            logger.info(f"Fetching: {url}")
            response = self.session.get(url, headers=self.headers, timeout=self.timeout)
            response.raise_for_status()
            
            logger.info(f"Successfully fetched: {url} (Status: {response.status_code})")
            return response.text
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching {url}: {e}")
            return None
    
    def fetch_multiple_urls(self, urls: List[str], verify_robots: bool = True) -> Dict[str, Optional[str]]:
        """
        Fetch multiple URLs
        
        Args:
            urls: List of URLs to fetch
            verify_robots: Check robots.txt before fetching
            
        Returns:
            Dictionary mapping URLs to content
        """
        results = {}
        for url in urls:
            results[url] = self.fetch_url(url, verify_robots)
        return results
    
    def close(self):
        """Close session"""
        self.session.close()
        logger.info("Session closed")


if __name__ == "__main__":
    scraper = WebScraper(rate_limit=2.0)
    content = scraper.fetch_url("https://example.com")
    if content:
        print(f"Fetched {len(content)} characters")
    scraper.close()
