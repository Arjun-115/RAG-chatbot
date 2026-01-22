from transformers import pipeline

generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-base",
    max_new_tokens=120
)

def generate_answer(prompt: str) -> str:
    result = generator(prompt)[0]["generated_text"]
    return result.strip()
