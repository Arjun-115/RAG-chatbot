def build_prompt(context, question):
    return f"""
Answer the question using the context below.

Context:
{context}

Question:
{question}
"""
