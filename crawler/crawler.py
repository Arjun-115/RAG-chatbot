from crawler.url_manager import URLManager
from crawler.extractor import extract_text
from crawler.robots_handler import allowed_by_robots
import requests

class WebsiteCrawler:
    def __init__(self, base_url):
        self.base_url = base_url
        self.url_manager = URLManager(base_url)

    def crawl(self):
        pages = []
        while self.url_manager.has_urls():
            url = self.url_manager.get_next_url()
            if not allowed_by_robots(url):
                continue

            try:
                response = requests.get(url, timeout=10)
                if response.status_code == 200:
                    text, links = extract_text(response.text, url)
                    pages.append({
                        "url": url,
                        "content": text
                    })
                    self.url_manager.add_urls(links)
            except Exception as e:
                print(f"Error crawling {url}: {e}")
        return pages
