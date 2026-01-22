from transformers import pipeline


class HuggingFaceLLM:
    def __init__(self):
        self.generator = pipeline(
            "text2text-generation",
            model="google/flan-t5-large",
            max_new_tokens=120,     # safer for CPU
            do_sample=False,        # deterministic answers
            temperature=0.2,        # factual, less hallucination
            device=-1               # force CPU (important)
        )

    def generate(self, prompt: str) -> str:
        result = self.generator(prompt)
        return result[0]["generated_text"]
