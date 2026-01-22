from typing import List
from fastapi import FastAPI
from pydantic import BaseModel
from scripts.run_ingestion import run_ingestion
from llm.hf_llm import HuggingFaceLLM

app = FastAPI()

vector_manager = None
chat_history: List[str] = []
MAX_HISTORY = 5

llm = HuggingFaceLLM()


@app.on_event("startup")
def startup_event():
    global vector_manager
    vector_manager = run_ingestion()
    app.state.vector_manager = vector_manager
    print("✅ Vector store ready (ChromaDB)")


@app.get("/")
def root():
    return {"status": "API is running 🚀"}


class QuestionRequest(BaseModel):
    question: str


@app.post("/ask")
def ask_question(payload: QuestionRequest):
    global chat_history

    # 1. Retrieve documents
    docs = app.state.vector_manager.search(payload.question, k=3)
    context = "\n\n".join([doc.page_content for doc in docs])

    # 2. Build conversation history
    history_text = "\n".join(chat_history[-MAX_HISTORY:])

    # 3. Build prompt with memory
    prompt = f"""
You are a helpful assistant.

Conversation history:
{history_text}

Use ONLY the context below to answer.
If the answer is not present, say "I don't know".

Context:
{context}

User question:
{payload.question}

Answer in one clear sentence:
"""

    # 4. Generate answer
    answer = llm.generate(prompt).strip()

    # 5. Save to memory
    chat_history.append(f"User: {payload.question}")
    chat_history.append(f"Assistant: {answer}")

    return {
        "question": payload.question,
        "answer": answer,
        "sources": list(set(doc.metadata.get("source") for doc in docs))
    }

