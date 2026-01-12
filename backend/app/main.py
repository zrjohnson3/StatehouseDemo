"""FastAPI application for Rhode Island Statehouse AI Demo."""
import os
from pathlib import Path
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware

from .config import get_settings
from .models import (
    QueryRequest, QueryResponse, IndexStatus, HealthResponse
)
from .rag_pipeline import get_rag_pipeline


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler - runs on startup and shutdown."""
    # Startup: Try to load existing index
    pipeline = get_rag_pipeline()
    
    # Check if we need to ingest sample documents
    docs_path = Path("./data/documents")
    if docs_path.exists() and pipeline.vectorstore is None:
        try:
            num_chunks = pipeline.ingest_documents(str(docs_path))
            print(f"✓ Ingested {num_chunks} document chunks on startup")
        except Exception as e:
            print(f"Note: Could not auto-ingest documents: {e}")
    elif pipeline.vectorstore is not None:
        print("✓ Loaded existing vector index from disk")
    else:
        print("⚠ No documents found. Add PDFs to ./data/documents and restart, or use /ingest endpoint")
    
    yield
    
    # Shutdown cleanup if needed
    print("Shutting down RI Statehouse AI Demo...")


# Create FastAPI app
app = FastAPI(
    title="Rhode Island Statehouse AI Demo",
    description="""
    A Retrieval-Augmented Generation (RAG) system for Rhode Island legislative documents.
    
    This demo showcases how AI can help citizens and legislators quickly find accurate 
    information in laws, bills, and government reports - with full source citations.
    
    **Features:**
    - Natural language questions about RI legislation
    - Answers grounded in actual document text
    - Source citations with relevant excerpts
    - Transparency in AI reasoning
    """,
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:3001",
        "http://localhost:5173",  # Vite default
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", response_model=HealthResponse)
async def root():
    """Health check and API status."""
    pipeline = get_rag_pipeline()
    status = pipeline.get_index_status()
    return HealthResponse(
        status="healthy",
        index_ready=status["index_ready"],
        document_count=status["total_documents"]
    )


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    pipeline = get_rag_pipeline()
    status = pipeline.get_index_status()
    return HealthResponse(
        status="healthy",
        index_ready=status["index_ready"],
        document_count=status["total_documents"]
    )


@app.post("/ask", response_model=QueryResponse)
async def ask_question(request: QueryRequest):
    """
    Ask a question about Rhode Island legislative documents.
    
    The system will:
    1. Convert your question to a semantic embedding
    2. Search for relevant document passages
    3. Use an LLM to generate an answer grounded in the sources
    4. Return the answer with citations
    """
    pipeline = get_rag_pipeline()
    
    try:
        response = pipeline.query(
            question=request.question,
            top_k=request.top_k
        )
        return response
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing question: {str(e)}"
        )


@app.get("/index/status", response_model=IndexStatus)
async def get_index_status():
    """Get information about the current document index."""
    pipeline = get_rag_pipeline()
    status = pipeline.get_index_status()
    return IndexStatus(**status)


@app.post("/ingest")
async def ingest_documents(documents_path: str = "./data/documents"):
    """
    Ingest documents from a directory into the vector store.
    
    By default, ingests from ./data/documents. Place PDF or TXT files there.
    """
    pipeline = get_rag_pipeline()
    
    if not Path(documents_path).exists():
        raise HTTPException(
            status_code=400,
            detail=f"Documents path does not exist: {documents_path}"
        )
    
    try:
        num_chunks = pipeline.ingest_documents(documents_path)
        return {
            "status": "success",
            "message": f"Successfully ingested documents",
            "chunks_created": num_chunks
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error ingesting documents: {str(e)}"
        )


# Demo-specific endpoints for educational display

@app.get("/demo/pipeline-steps")
async def get_pipeline_steps():
    """
    Return a description of RAG pipeline steps for educational UI display.
    """
    return {
        "steps": [
            {
                "id": 1,
                "name": "Question Input",
                "description": "User submits a natural language question",
                "icon": "message-circle"
            },
            {
                "id": 2,
                "name": "Embedding",
                "description": "Question is converted to a numerical vector (embedding) that captures its meaning",
                "icon": "hash"
            },
            {
                "id": 3,
                "name": "Vector Search",
                "description": "The question embedding is compared against document embeddings to find relevant passages",
                "icon": "search"
            },
            {
                "id": 4,
                "name": "Context Assembly",
                "description": "Top matching document passages are retrieved and formatted as context",
                "icon": "file-text"
            },
            {
                "id": 5,
                "name": "LLM Generation",
                "description": "The language model generates an answer using ONLY the retrieved context",
                "icon": "cpu"
            },
            {
                "id": 6,
                "name": "Citation",
                "description": "Answer is returned with source citations for transparency",
                "icon": "check-circle"
            }
        ]
    }


if __name__ == "__main__":
    import uvicorn
    settings = get_settings()
    uvicorn.run(app, host=settings.host, port=settings.port)
