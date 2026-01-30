import ollama

class OllamaLLM:
    def __init__(self, model: str):
        self.model = model

    def generate(self, prompt: str) -> str:
        response = ollama.chat(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a helpful AI assistant. Answer ONLY from the provided context."},
                {"role": "user", "content": prompt}
            ]
        )
        return response["message"]["content"]
