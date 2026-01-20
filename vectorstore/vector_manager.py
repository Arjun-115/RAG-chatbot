from vectorstore.faiss_index import FAISSIndex

class VectorManager:
    def __init__(self):
        self.index = FAISSIndex()

    def add_vectors(self, embeddings):
        for e in embeddings:
            self.index.add(e["embedding"], e)

    def search(self, query_embedding):
        return self.index.search(query_embedding)
