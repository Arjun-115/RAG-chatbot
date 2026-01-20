from fastapi import APIRouter
from rag.rag_pipeline import rag_answer
from vectorstore.vector_manager import VectorManager
from scripts.run_ingestion import run_ingestion

router = APIRouter()

# Load website data ONCE when server starts
vector_manager = run_ingestion()

@router.post("/chat")
def chat(query: str):
    answer = rag_answer(query, vector_manager)
    return {"answer": answer}
