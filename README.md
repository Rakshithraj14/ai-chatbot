# AI Chatbot - RAG-Powered Document Knowledge Base

An intelligent chatbot application that leverages **Retrieval-Augmented Generation (RAG)**, vector databases, and semantic search to answer questions based on uploaded PDF documents.

## 🎯 Project Overview

This application combines modern LLMs with semantic search to create an intelligent Q&A system. Users can upload PDF documents, and the chatbot indexes their content for semantic retrieval and generates contextually relevant answers using an LLM.

### Key Features
- **PDF Upload & Processing** - Extract and process text from PDF documents
- **Semantic Search** - Uses sentence embeddings for intelligent document retrieval
- **Vector Store** - FAISS-based vector database for efficient similarity search
- **LLM Integration** - Powered by Ollama for local LLM inference
- **Interactive UI** - Streamlit-based user interface for easy interaction
- **Configuration** - Fully customizable settings via environment variables

## Project Structure

```
ai-chatbot/
├── backend/                    # Backend API and core logic
│   ├── config.py              # Configuration management
│   ├── main.py                # FastAPI application entry point
│   ├── requirements.txt        # Python dependencies
│   ├── llm/
│   │   └── ollama_llm.py      # Ollama LLM integration
│   ├── rag/                   # Retrieval-Augmented Generation modules
│   │   ├── chunker.py         # Document chunking for RAG
│   │   ├── embedder.py        # Text embedding generation
│   │   ├── generator.py       # Answer generation from retrieved context
│   │   └── retriever.py       # Query retrieval from vector store
│   ├── utils/
│   │   └── pdf_processor.py   # PDF text extraction
│   └── vector_store/
│       └── faiss_index.py     # FAISS vector database implementation
├── ui/
│   └── app.py                 # Streamlit frontend application
├── vector_store_data/         # Persistent vector store storage
└── README.md                  # This file
```

## 🔧 Technical Stack

### Backend
- **FastAPI** - High-performance Python web framework
- **Ollama** - Local LLM inference engine
- **Sentence Transformers** - Semantic embeddings (all-MiniLM-L6-v2)
- **FAISS** - Meta's vector similarity search library
- **LangChain** - Text splitting and document processing
- **PyMuPDF** - PDF text extraction

### Frontend
- **Streamlit** - Interactive Python web UI framework

## Getting Started

### Prerequisites
- Python 3.8+
- Ollama installed and running ([Download Ollama](https://ollama.ai))
- Required LLM model (default: llama3.1:8b)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ai-chatbot
   ```

2. **Install dependencies**
   ```bash
   pip install -r backend/requirements.txt
   ```

3. **Set up environment variables** (create `.env` file in root):
   ```env
   # LLM Configuration
   LLM_MODEL=llama3.1:8b
   OLLAMA_BASE_URL=http://localhost:11434

   # Vector Store
   VECTOR_STORE_PATH=./vector_store_data

   # Embeddings
   EMBEDDING_MODEL=all-MiniLM-L6-v2

   # RAG Settings
   CHUNK_SIZE=800
   CHUNK_OVERLAP=200
   TOP_K_RESULTS=5
   MAX_TOKENS=2000

   # File Upload
   MAX_FILE_SIZE_MB=10
   ```

4. **Start Ollama** (in a separate terminal):
   ```bash
   ollama serve
   ```

   Then pull the required model:
   ```bash
   ollama pull llama3.1:8b
   ```

### Running the Application

1. **Start the FastAPI backend**:
   ```bash
   uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
   ```

2. **Start the Streamlit frontend** (in a new terminal):
   ```bash
   streamlit run ui/app.py
   ```

3. **Access the UI**:
   Open your browser and navigate to `http://localhost:8501`

## How It Works

### Workflow

1. **PDF Upload**
   - User uploads a PDF document via the Streamlit UI
   - Text is extracted using PyMuPDF
   - Backend stores the file temporarily

2. **Document Processing & Indexing**
   - DocumentChunker splits text into overlapping chunks (configurable size)
   - Chunks are embedded using sentence transformers
   - Embeddings are stored in the FAISS vector database
   - Metadata (filename, chunk index) is preserved

3. **Query Processing**
   - User question is embedded using the same model
   - FAISS retrieves top-K most similar chunks
   - Retrieved context is sent to the LLM generator

4. **Answer Generation**
   - Generator combines question + retrieved context
   - Ollama LLM generates a contextually relevant answer
   - Answer is returned to the UI

### Key Components

#### **DocumentChunker** (`backend/rag/chunker.py`)
- Splits documents into overlapping chunks
- Uses `RecursiveCharacterTextSplitter` for intelligent splitting
- Preserves metadata for chunk tracking

#### **Embedder** (`backend/rag/embedder.py`)
- Converts text to semantic embeddings
- Uses Sentence Transformers for efficiency
- Supports both text and query embeddings

#### **Retriever** (`backend/rag/retriever.py`)
- Searches vector store for relevant chunks
- Returns top-K results based on similarity

#### **Generator** (`backend/rag/generator.py`)
- Creates prompts with question + context
- Calls Ollama LLM for answer generation
- Handles token limits and response formatting

#### **FaissIndex** (`backend/vector_store/faiss_index.py`)
- Manages FAISS vector database
- Supports add/search operations
- Persists embeddings to disk

## ⚙️ Configuration

All settings can be customized via environment variables in `.env`:

| Variable | Default | Description |
|----------|---------|-------------|
| `LLM_MODEL` | `llama3.1:8b` | Ollama model identifier |
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama API endpoint |
| `EMBEDDING_MODEL` | `all-MiniLM-L6-v2` | Sentence Transformer model |
| `CHUNK_SIZE` | `800` | Document chunk size (words) |
| `CHUNK_OVERLAP` | `200` | Overlap between chunks |
| `TOP_K_RESULTS` | `5` | Number of retrieved chunks |
| `MAX_FILE_SIZE_MB` | `10` | Maximum upload file size |
| `MAX_TOKENS` | `2000` | Maximum LLM response tokens |
| `VECTOR_STORE_PATH` | `./vector_store_data` | Vector store storage location |

## 🔌 API Endpoints

### POST `/upload`
Upload and index a PDF document.

**Request:**
```bash
curl -X POST "http://localhost:8000/upload" \
  -F "file=@document.pdf"
```

**Response:**
```json
{
  "chunks_indexed": 42
}
```

### POST `/ask`
Ask a question about indexed documents.

**Request:**
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the main topic?"}'
```

**Response:**
```json
{
  "answer": "The document discusses..."
}
```

## UI Features

- **Clean, centered interface** using Streamlit
- **Real-time document indexing** with progress indicator
- **Interactive Q&A** with responsive answers
- **Status feedback** for upload success/failure
- **Markdown-formatted answers** for better readability

## Dependencies

See `backend/requirements.txt` for complete list:
- FastAPI & Uvicorn
- Streamlit
- Sentence Transformers
- FAISS
- LangChain
- PyMuPDF
- Ollama Python client
- Python-multipart

## Troubleshooting

### "Ollama connection refused"
- Ensure Ollama is running: `ollama serve`
- Check `OLLAMA_BASE_URL` in `.env`

### "Model not found"
- Pull the model: `ollama pull llama3.1:8b`
- Verify model name in `.env`

### Slow embeddings
- Consider using a smaller embedding model
- Reduce `CHUNK_SIZE` for faster processing

### Memory issues
- Reduce `MAX_TOKENS` in configuration
- Use FAISS CPU instead of GPU version if needed

## Security Notes

- File uploads are limited to PDF format
- Maximum file size enforced (default 10MB)
- No PII is stored unless present in uploaded documents
- Local LLM execution (no external API calls)


## 🤝 Contributing

Contributions are welcome! Please follow standard Git workflow:
1. Create a feature branch
2. Make your changes
3. Submit a pull request
