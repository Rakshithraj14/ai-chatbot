import faiss
import numpy as np
import os
import pickle
from backend.config import config

class FaissIndex:
    def __init__(self, dim):
        self.index = faiss.IndexFlatL2(dim)
        self.documents = []

    def add(self, embeddings, docs):
        self.index.add(np.array(embeddings).astype("float32"))
        self.documents.extend(docs)

    def search(self, query_embedding, k):
        distances, indices = self.index.search(
            np.array([query_embedding]).astype("float32"),
            k
        )
        return [self.documents[i] for i in indices[0]]

    def save(self):
        faiss.write_index(self.index, f"{config.VECTOR_STORE_PATH}/index.faiss")
        with open(f"{config.VECTOR_STORE_PATH}/docs.pkl", "wb") as f:
            pickle.dump(self.documents, f)

    def load(self):
        self.index = faiss.read_index(f"{config.VECTOR_STORE_PATH}/index.faiss")
        with open(f"{config.VECTOR_STORE_PATH}/docs.pkl", "rb") as f:
            self.documents = pickle.load(f)
