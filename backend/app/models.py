"""Pydantic models for API request/response schemas."""
from pydantic import BaseModel, Field
from typing import Optional


class Source(BaseModel):
    """A source document citation."""
    title: str = Field(..., description="Document title or filename")
    page: Optional[int] = Field(None, description="Page number if applicable")
    snippet: str = Field(..., description="Relevant text excerpt from the source")
    relevance_score: Optional[float] = Field(None, description="Similarity score 0-1")


class QueryRequest(BaseModel):
    """Request body for the /ask endpoint."""
    question: str = Field(..., description="User's natural language question", min_length=3)
    top_k: Optional[int] = Field(None, description="Number of sources to retrieve", ge=1, le=10)


class QueryResponse(BaseModel):
    """Response from the /ask endpoint."""
    answer: str = Field(..., description="AI-generated answer grounded in sources")
    sources: list[Source] = Field(default_factory=list, description="Source citations")
    processing_time_ms: float = Field(..., description="Time taken to process the query")


class DocumentInfo(BaseModel):
    """Information about an indexed document."""
    filename: str
    title: str
    num_chunks: int
    pages: Optional[int] = None


class IndexStatus(BaseModel):
    """Status of the document index."""
    total_documents: int
    total_chunks: int
    documents: list[DocumentInfo]
    index_ready: bool


class HealthResponse(BaseModel):
    """Health check response."""
    status: str
    index_ready: bool
    document_count: int
