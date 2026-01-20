from rag.retriever import retrieve
from rag.prompt_template import build_prompt
from rag.generator import generate_answer

def rag_answer(question, vector_manager):
    docs = retrieve(question, vector_manager)
    context = " ".join([d[1]["text"] for d in docs])
    prompt = build_prompt(context, question)
    return generate_answer(prompt)
