def build_prompt(context, question):
    return f"""
You are an expert computer science tutor.

Use ONLY the information in the context below.
Answer in 2–4 full sentences.
Do NOT answer with a single word or phrase.
Explain clearly like teaching a beginner.

Context:
{context}

Question:
{question}

Answer:
"""
