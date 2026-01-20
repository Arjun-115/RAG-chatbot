class FAISSIndex:
    def __init__(self):
        self.vectors = []

    def add(self, embedding, metadata):
        self.vectors.append((embedding, metadata))

    def search(self, query_embedding, top_k=3):
        return self.vectors[:top_k]
