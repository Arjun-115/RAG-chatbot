import faiss
import os
import pickle
import numpy as np

INDEX_DIR = "vectorstore/index_store"
INDEX_FILE = os.path.join(INDEX_DIR, "index.faiss")
META_FILE = os.path.join(INDEX_DIR, "metadata.pkl")

class FAISSIndex:
    def __init__(self, dim=384):
        self.dim = dim
        self.index = None
        self.metadata = []

        os.makedirs(INDEX_DIR, exist_ok=True)

        if os.path.exists(INDEX_FILE) and os.path.exists(META_FILE):
            self.load()
        else:
            self.index = faiss.IndexFlatL2(self.dim)

    def add(self, vector, meta):
        vector = np.array([vector]).astype("float32")
        self.index.add(vector)
        self.metadata.append(meta)

    def search(self, query_vector, k=5):
        query_vector = np.array([query_vector]).astype("float32")
        scores, indices = self.index.search(query_vector, k)

        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx < len(self.metadata):
                results.append((score, self.metadata[idx]))

        return results

    def save(self):
        faiss.write_index(self.index, INDEX_FILE)
        with open(META_FILE, "wb") as f:
            pickle.dump(self.metadata, f)

    def load(self):
        self.index = faiss.read_index(INDEX_FILE)
        with open(META_FILE, "rb") as f:
            self.metadata = pickle.load(f)
