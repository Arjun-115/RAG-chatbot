from crawler.crawler import WebsiteCrawler
from crawler.extractor import extract_text
from vectorstore.vector_manager import VectorManager

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

import requests


def run_ingestion():
    base_url = "https://en.wikipedia.org/wiki/Data_structure"

    crawler = WebsiteCrawler(base_url)
    vector_manager = VectorManager()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    print("🔍 Crawling website...")
    pages = crawler.crawl()

    # Fallback if crawler finds nothing
    if not pages:
        print("⚠️ No pages found via crawl, forcing base URL ingestion")

        response = requests.get(
            base_url,
            timeout=10,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        if response.status_code == 200:
            text = extract_text(base_url, response.text)
            if text.strip():
                pages = [{
                    "url": base_url,
                    "content": text
                }]

    print(f"📄 Pages found: {len(pages)}")

    documents = []

    for page in pages:
        text = page["content"]
        docs = splitter.create_documents(
            [text],
            metadatas=[{"source": page["url"]}]
        )
        documents.extend(docs)

    vector_manager.add_documents(documents)

    print("✅ Ingestion completed using ChromaDB")
    return vector_manager


if __name__ == "__main__":
    run_ingestion()
