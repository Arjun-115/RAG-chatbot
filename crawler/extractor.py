from bs4 import BeautifulSoup
from urllib.parse import urljoin

def extract_text(html, base_url):
    soup = BeautifulSoup(html, "html.parser")

    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()

    text = soup.get_text(separator=" ", strip=True)

    links = []
    for a in soup.find_all("a", href=True):
        links.append(urljoin(base_url, a["href"]))

    return text, links
