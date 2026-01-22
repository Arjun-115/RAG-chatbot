from fastapi import APIRouter, Request
from api.schemas import ChatRequest, ChatResponse
from rag.rag_pipeline import rag_answer

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest, req: Request):
    vector_manager = req.app.state.vector_manager
    return rag_answer(request.query, vector_manager)