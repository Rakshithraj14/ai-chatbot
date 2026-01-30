from fastapi import FastAPI, UploadFile
from backend.config import config
from backend.utils.pdf_processor import extract_text_from_pdf
from backend.rag.chunker import DocumentChunker
from backend.rag.embedder import embedder
from backend.vector_store.faiss_index import FaissIndex
from backend.rag.retriever import Retriever
from backend.rag.generator import Generator

config.validate()

app = FastAPI()

vector_store = None
retriever = None
generator = Generator()
chunker = DocumentChunker()

@app.post("/upload")
async def upload(file: UploadFile):
    global vector_store, retriever

    text = extract_text_from_pdf(await file.read())
    chunks = chunker.chunk_text(text, {"filename": file.filename})

    texts = [c["text"] for c in chunks]
    embeddings = embedder.embed_texts(texts)

    vector_store = FaissIndex(embedder.dimension())
    vector_store.add(embeddings, chunks)
    retriever = Retriever(vector_store)

    return {"chunks_indexed": len(chunks)}

@app.post("/ask")
async def ask(question: str):
    query_embedding = embedder.embed_query(question)
    retrieved = retriever.retrieve(query_embedding)
    answer = generator.generate(question, retrieved)
    return {"answer": answer}
