from typing import List
from fastapi import FastAPI
from pydantic import BaseModel

from scripts.run_ingestion import run_ingestion
from llm.hf_llm import HuggingFaceLLM

app = FastAPI()

# ---------------- GLOBAL STATE ----------------

chat_history: List[str] = []
MAX_HISTORY = 5

llm = HuggingFaceLLM()

# ---------------- STARTUP ----------------

@app.on_event("startup")
def startup_event():
    app.state.vector_manager = None
    print("🚀 API started. Waiting for ingestion...")

# ---------------- ROOT ----------------

@app.get("/")
def root():
    return {"status": "API is running 🚀"}

# ---------------- SCHEMAS ----------------

class QuestionRequest(BaseModel):
    question: str


class IngestRequest(BaseModel):
    urls: List[str]

# ---------------- HELPERS ----------------

def is_followup(question: str) -> bool:
    followup_keywords = [
        "example", "why", "how", "explain", "tell me more",
        "benefit", "uses", "use", "types"
    ]

    return (
        len(question.split()) <= 4
        or any(k in question.lower() for k in followup_keywords)
    )

# ---------------- INGEST ENDPOINT ----------------

@app.post("/ingest")
def ingest_urls(payload: IngestRequest):
    vector_manager = run_ingestion(payload.urls)
    app.state.vector_manager = vector_manager

    return {
        "status": "success",
        "ingested_urls": payload.urls
    }

# ---------------- ASK ENDPOINT ----------------

@app.post("/ask")
def ask_question(payload: QuestionRequest):
    global chat_history

    # 🚫 Guard: No ingestion yet
    if app.state.vector_manager is None:
        return {
            "question": payload.question,
            "answer": "Please ingest a website first.",
            "sources": []
        }

    question = payload.question.strip()

    # 🔁 Reset memory if new topic
    if not is_followup(question):
        chat_history.clear()

    # 🔎 Build search query
    if chat_history and is_followup(question):
        search_query = chat_history[-2] + " " + question
    else:
        search_query = question

    # ✨ Improve example queries
    if "example" in question.lower():
        search_query = f"example of {search_query}"

    # 📄 Retrieve documents
    docs = app.state.vector_manager.search(search_query, k=3)

    if not docs:
        return {
            "question": question,
            "answer": "I don't know",
            "sources": []
        }

    # 🔗 Handle link / source questions
    link_keywords = ["link", "url", "website", "source", "page", "read more"]

    if any(word in question.lower() for word in link_keywords):
        source = docs[0].metadata.get("source")
        return {
            "question": question,
            "answer": f"You can read more here: {source}",
            "sources": [source]
        }

    # 🧠 Build context
    context = "\n\n".join(doc.page_content for doc in docs)
    history_text = "\n".join(chat_history[-MAX_HISTORY:])

    # ✍️ Prompt
    prompt = f"""
You are a helpful assistant.

Conversation history:
{history_text}

Use ONLY the context below to answer.
If the answer is not present, say "I don't know".

Context:
{context}

User question:
{question}

Answer in one clear sentence:
"""

    # 🤖 Generate answer
    answer = llm.generate(prompt).strip()

    # 💾 Update memory
    chat_history.append(f"User: {question}")
    chat_history.append(f"Assistant: {answer}")

    return {
        "question": question,
        "answer": answer,
        "sources": list(set(doc.metadata.get("source") for doc in docs))
    }
