import os
from dotenv import load_dotenv

load_dotenv()

class Config:

    # File upload settings
    MAX_FILE_SIZE_MB = int(os.getenv("MAX_FILE_SIZE_MB", 10))
    ALLOWED_EXTENSIONS = {".pdf"}

    # Vector store
    VECTOR_STORE_PATH = os.getenv("VECTOR_STORE_PATH", "./vector_store_data")

    # Embeddings
    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")

    # RAG settings
    CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 800))
    CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 200))
    TOP_K_RESULTS = int(os.getenv("TOP_K_RESULTS", 5))

    # LLM (Ollama)
    LLM_MODEL = os.getenv("OLLAMA_MODEL") or os.getenv("LLM_MODEL", "llama3.1:8b")
    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    MAX_TOKENS = int(os.getenv("MAX_TOKENS", 2000))

    @classmethod
    def validate(cls):
        if not cls.LLM_MODEL:
            raise ValueError("OLLAMA_MODEL or LLM_MODEL is not set in the environment!")
        os.makedirs(cls.VECTOR_STORE_PATH, exist_ok=True)
        os.environ.setdefault("OLLAMA_HOST", cls.OLLAMA_BASE_URL)

config = Config()
config.validate()
