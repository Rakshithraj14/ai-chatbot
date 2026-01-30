import ollama
from backend.config import config

class Generator:
    def __init__(self):
        self.model = config.LLM_MODEL

    def generate(self, question, retrieved_chunks):
        if not retrieved_chunks:
            return "I don't know based on the uploaded documents."

        context = "\n\n".join(
            f"[Source {i+1}]\n{c['text']}"
            for i, c in enumerate(retrieved_chunks)
        )

        prompt = f"""
Answer ONLY using the context below.
If the answer is not in the context, say "I don't know".

Context:
{context}

Question:
{question}
"""

        response = ollama.chat(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": "You are a RAG-based assistant. Answer strictly from the context."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"].strip()
