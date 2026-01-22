from bs4 import BeautifulSoup
import re

def extract_text(url: str, html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")

    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()

    texts = []

    for elem in soup.find_all("p"):
        text = elem.get_text(" ", strip=True)
        if len(text.split()) >= 5:
            texts.append(text)

    clean_text = " ".join(texts)
    clean_text = re.sub(r"\s+", " ", clean_text)

    print(f"EXTRACTED TEXT LENGTH ({url}):", len(clean_text))
    print("SAMPLE TEXT:", clean_text[:200])

    return clean_text
