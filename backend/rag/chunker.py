from langchain_text_splitters import RecursiveCharacterTextSplitter
from typing import List, Dict
from backend.config import config

class DocumentChunker:
    def __init__(self):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=config.CHUNK_SIZE,
            chunk_overlap=config.CHUNK_OVERLAP,
            separators=["\n\n", "\n", ". ", " ", ""],
            length_function=lambda x: len(x.split()),
        )

    def chunk_text(self, text: str, metadata: Dict = None) -> List[Dict]:
        if not text.strip():
            return []

        chunks = self.splitter.split_text(text)
        results = []

        for i, chunk in enumerate(chunks):
            results.append({
                "text": chunk.strip(),
                "metadata": {
                    "chunk_index": i,
                    "total_chunks": len(chunks),
                    **(metadata or {})
                }
            })

        return results
