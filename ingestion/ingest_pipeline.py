from ingestion.clean_text import clean_text
from ingestion.chunker import chunk_text
from ingestion.embedder import generate_embedding

def ingest_document(doc):
    # ✅ FIX: support both "content" and "text"
    content = doc.get("content") or doc.get("text")

    if not content:
        raise ValueError(f"Document missing content. Keys found: {doc.keys()}")

    cleaned = clean_text(content)
    chunks = chunk_text(cleaned)

    embeddings = []
    for chunk in chunks:
        embeddings.append({
            "text": chunk,
            "embedding": generate_embedding(chunk),
            "url": doc["url"]
        })

    return embeddings
