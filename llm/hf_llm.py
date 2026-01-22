from transformers import pipeline


class HuggingFaceLLM:
    def __init__(self):
        self.generator = pipeline(
            "text2text-generation",
            model="google/flan-t5-base",
            max_new_tokens=200
        )

    def generate(self, prompt: str) -> str:
        result = self.generator(prompt)
        return result[0]["generated_text"]
