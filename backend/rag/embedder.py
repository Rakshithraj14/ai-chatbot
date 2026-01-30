from sentence_transformers import SentenceTransformer
import numpy as np
from backend.config import config

class Embedder:
    _model = None

    def __init__(self):
        if not Embedder._model:
            Embedder._model = SentenceTransformer(config.EMBEDDING_MODEL)

    def embed_texts(self, texts):
        return Embedder._model.encode(
            texts,
            convert_to_numpy=True,
            show_progress_bar=len(texts) > 10
        )

    def embed_query(self, query: str) -> np.ndarray:
        return self.embed_texts([query])[0]

    def dimension(self):
        return Embedder._model.get_sentence_embedding_dimension()

embedder = Embedder()
