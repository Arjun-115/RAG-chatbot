from crawler.crawler import WebsiteCrawler
from ingestion.ingest_pipeline import ingest_document
from vectorstore.vector_manager import VectorManager

def run_ingestion():
    base_url = "https://kitcbe.com/"  # change later
    crawler = WebsiteCrawler(base_url)
    vector_manager = VectorManager()

    print("🔍 Crawling website...")
    pages = crawler.crawl()

    print(f"📄 Pages found: {len(pages)}")

    for page in pages:
        embeddings = ingest_document(page)
        vector_manager.add_vectors(embeddings)

    print("✅ Ingestion completed!")
    return vector_manager

if __name__ == "__main__":
    run_ingestion()
