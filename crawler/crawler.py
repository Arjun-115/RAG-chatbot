import requests
from crawler.extractor import extract_text

class WebsiteCrawler:
    def __init__(self, base_url: str):
        self.base_url = base_url

    def crawl(self):
        pages = []

        try:
            response = requests.get(self.base_url, timeout=10)
            if response.status_code == 200:
                text = extract_text(self.base_url, response.text)

                if text.strip():
                    pages.append({
                        "url": self.base_url,
                        "text": text
                    })

        except Exception as e:
            print(f"Error crawling {self.base_url}: {e}")

        return pages
