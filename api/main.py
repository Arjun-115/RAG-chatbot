from fastapi import FastAPI
from api.routes import router

app = FastAPI(title="RAG Website Chatbot")
app.include_router(router)
