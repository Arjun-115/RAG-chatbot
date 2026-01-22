from vectorstore.chroma_index import ChromaIndex


class VectorManager:
    def __init__(self):
        self.index = ChromaIndex()

    def add_documents(self, documents):
        self.index.add_documents(documents)

    def search(self, query, k=5):
        return self.index.similarity_search(query, k)
