from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings


class ChromaIndex:
    def __init__(self, persist_dir="chroma_db"):
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        self.vectorstore = Chroma(
            persist_directory=persist_dir,
            embedding_function=self.embeddings
        )

    def add_documents(self, documents):
        self.vectorstore.add_documents(documents)
        self.vectorstore.persist()

    def similarity_search(self, query, k=5):
        return self.vectorstore.similarity_search(query, k=k)
