from backend.config import config

class Retriever:
    def __init__(self, vector_store):
        self.vector_store = vector_store

    def retrieve(self, query_embedding):
        return self.vector_store.search(
            query_embedding,
            config.TOP_K_RESULTS
        )
