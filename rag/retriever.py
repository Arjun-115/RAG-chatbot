from ingestion.embedder import generate_embedding

def retrieve(query, vector_manager):
    query_embedding = generate_embedding(query)
    return vector_manager.search(query_embedding)
