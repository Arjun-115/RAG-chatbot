from crawler.crawler import WebsiteCrawler
from vectorstore.vector_manager import VectorManager
from langchain_text_splitters import RecursiveCharacterTextSplitter


def run_ingestion(urls: list[str]):
    vector_manager = VectorManager()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    all_documents = []

    for base_url in urls:
        print(f"🔍 Ingesting: {base_url}")

        crawler = WebsiteCrawler(base_url)
        pages = crawler.crawl()

        print(f"📄 Pages found for {base_url}: {len(pages)}")

        for page in pages:
            content = page.get("content", "").strip()

            # 🚫 Skip empty / blocked pages
            if len(content) < 300:
                print(f"⏭️ Skipping weak page: {page.get('url')}")
                continue

            docs = splitter.create_documents(
                [content],
                metadatas=[{"source": page.get("url")}]
            )

            all_documents.extend(docs)

    if not all_documents:
        print("⚠️ No valid documents found")
        return vector_manager

    vector_manager.add_documents(all_documents)
    print("✅ Ingestion completed")

    return vector_manager
