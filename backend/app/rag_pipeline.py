"""RAG Pipeline - Document ingestion, indexing, and retrieval."""
import os
import time
from pathlib import Path
from typing import Optional

from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.documents import Document

from .config import get_settings
from .models import Source, QueryResponse


# System prompt for the RAG chain
RAG_SYSTEM_PROMPT = """You are the Rhode Island Legislative AI Assistant, designed to help citizens and legislators understand Rhode Island laws, bills, and government documents.

Your role is to:
1. Answer questions accurately based ONLY on the provided document excerpts
2. Always cite your sources using the document titles and section numbers
3. Be clear and concise, using language accessible to non-lawyers
4. If the documents don't contain enough information to answer, say so honestly

When answering:
- Quote directly from sources when possible
- Use format like "(Source: Document Title, Section X)" for citations
- If multiple documents are relevant, synthesize information from all of them
- Never make up information not present in the provided documents

Remember: Accuracy and transparency are paramount for legislative information."""

RAG_USER_PROMPT = """Based on the following Rhode Island legislative documents, please answer the question.

DOCUMENTS:
{context}

QUESTION: {question}

Please provide a clear, accurate answer with citations to the source documents."""


class RAGPipeline:
    """Manages document ingestion, vector storage, and retrieval-augmented generation."""
    
    def __init__(self):
        self.settings = get_settings()
        self._embeddings: Optional[OpenAIEmbeddings] = None
        self._vectorstore: Optional[Chroma] = None
        self._llm: Optional[ChatOpenAI] = None
        self._documents_metadata: dict = {}
        
    @property
    def embeddings(self) -> OpenAIEmbeddings:
        """Lazy-load embeddings model."""
        if self._embeddings is None:
            self._embeddings = OpenAIEmbeddings(
                model=self.settings.embedding_model,
                openai_api_key=self.settings.openai_api_key
            )
        return self._embeddings
    
    @property
    def llm(self) -> ChatOpenAI:
        """Lazy-load LLM."""
        if self._llm is None:
            self._llm = ChatOpenAI(
                model=self.settings.llm_model,
                openai_api_key=self.settings.openai_api_key,
                temperature=0.1,  # Low temperature for factual responses
                max_tokens=1024,
                timeout=30.0,  # Timeout for API calls
                max_retries=2  # Retry failed requests
            )
        return self._llm
    
    @property
    def vectorstore(self) -> Optional[Chroma]:
        """Get the vector store, loading from disk if available."""
        if self._vectorstore is None:
            persist_dir = Path(self.settings.chroma_persist_directory)
            if persist_dir.exists() and any(persist_dir.iterdir()):
                try:
                    self._vectorstore = Chroma(
                        persist_directory=str(persist_dir),
                        embedding_function=self.embeddings,
                        collection_name=self.settings.collection_name
                    )
                    # Reconstruct metadata from vectorstore if not already loaded
                    if not self._documents_metadata:
                        self._reconstruct_metadata()
                except Exception as e:
                    print(f"Could not load existing vectorstore: {e}")
        return self._vectorstore
    
    def _reconstruct_metadata(self):
        """Reconstruct document metadata from the vectorstore."""
        if self._vectorstore is None:
            return
        
        try:
            # Get all documents from the vectorstore
            collection = self._vectorstore._collection
            results = collection.get()
            
            # Extract unique source files from metadata
            seen_files = set()
            for metadata in results.get('metadatas', []):
                if metadata and 'source_file' in metadata:
                    source_file = metadata['source_file']
                    if source_file not in seen_files:
                        seen_files.add(source_file)
                        title = metadata.get('title', source_file.replace('_', ' ').title())
                        self._documents_metadata[source_file] = {
                            "title": title,
                            "pages": 1,  # Approximate
                            "type": "pdf" if source_file.endswith('.pdf') else "text"
                        }
        except Exception as e:
            print(f"Warning: Could not reconstruct metadata: {e}")
    
    def ingest_documents(self, documents_path: str) -> int:
        """
        Ingest documents from a directory into the vector store.
        
        Args:
            documents_path: Path to directory containing PDFs and text files
            
        Returns:
            Number of chunks indexed
        """
        docs_path = Path(documents_path)
        if not docs_path.exists():
            raise ValueError(f"Documents path does not exist: {documents_path}")
        
        all_documents: list[Document] = []
        
        # Load PDFs
        pdf_files = list(docs_path.glob("*.pdf"))
        for pdf_file in pdf_files:
            try:
                loader = PyPDFLoader(str(pdf_file))
                docs = loader.load()
                # Add source metadata
                for doc in docs:
                    doc.metadata["source_file"] = pdf_file.name
                    doc.metadata["title"] = pdf_file.stem.replace("_", " ").title()
                all_documents.extend(docs)
                self._documents_metadata[pdf_file.name] = {
                    "title": pdf_file.stem.replace("_", " ").title(),
                    "pages": len(docs),
                    "type": "pdf"
                }
            except Exception as e:
                print(f"Error loading PDF {pdf_file}: {e}")
        
        # Load text files
        txt_files = list(docs_path.glob("*.txt"))
        for txt_file in txt_files:
            try:
                loader = TextLoader(str(txt_file))
                docs = loader.load()
                for doc in docs:
                    doc.metadata["source_file"] = txt_file.name
                    doc.metadata["title"] = txt_file.stem.replace("_", " ").title()
                all_documents.extend(docs)
                self._documents_metadata[txt_file.name] = {
                    "title": txt_file.stem.replace("_", " ").title(),
                    "pages": 1,
                    "type": "text"
                }
            except Exception as e:
                print(f"Error loading text file {txt_file}: {e}")
        
        if not all_documents:
            raise ValueError("No documents found to ingest")
        
        # Split documents into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.settings.chunk_size,
            chunk_overlap=self.settings.chunk_overlap,
            length_function=len,
            separators=["\n\n", "\n", ". ", " ", ""]
        )
        chunks = text_splitter.split_documents(all_documents)
        
        # Create vector store
        persist_dir = Path(self.settings.chroma_persist_directory)
        persist_dir.mkdir(parents=True, exist_ok=True)
        
        self._vectorstore = Chroma.from_documents(
            documents=chunks,
            embedding=self.embeddings,
            persist_directory=str(persist_dir),
            collection_name=self.settings.collection_name
        )
        
        return len(chunks)
    
    def query(self, question: str, top_k: Optional[int] = None) -> QueryResponse:
        """
        Process a question through the RAG pipeline.
        
        Args:
            question: User's natural language question
            top_k: Number of documents to retrieve (default from settings)
            
        Returns:
            QueryResponse with answer and source citations
        """
        start_time = time.time()
        
        if self.vectorstore is None:
            return QueryResponse(
                answer="The document index is not yet initialized. Please ingest documents first.",
                sources=[],
                processing_time_ms=0
            )
        
        k = top_k or self.settings.top_k_results
        
        # Retrieve relevant documents (limit to top results for speed)
        docs_with_scores = self.vectorstore.similarity_search_with_relevance_scores(
            question, k=min(k, 5)  # Cap at 5 for performance
        )
        
        if not docs_with_scores:
            return QueryResponse(
                answer="I couldn't find any relevant information in the legislative documents to answer your question.",
                sources=[],
                processing_time_ms=(time.time() - start_time) * 1000
            )
        
        # Build context from retrieved documents
        context_parts = []
        sources = []
        
        for i, (doc, score) in enumerate(docs_with_scores, 1):
            # Format context for LLM
            source_info = doc.metadata.get("title", doc.metadata.get("source_file", "Unknown"))
            page = doc.metadata.get("page", None)
            page_str = f", Page {page + 1}" if page is not None else ""
            
            context_parts.append(f"[Document {i}: {source_info}{page_str}]\n{doc.page_content}")
            
            # Build source citation
            sources.append(Source(
                title=source_info,
                page=page + 1 if page is not None else None,
                snippet=doc.page_content[:500] + "..." if len(doc.page_content) > 500 else doc.page_content,
                relevance_score=round(score, 3)
            ))
        
        context = "\n\n---\n\n".join(context_parts)
        
        # Generate answer using LLM
        prompt = ChatPromptTemplate.from_messages([
            ("system", RAG_SYSTEM_PROMPT),
            ("human", RAG_USER_PROMPT)
        ])
        
        chain = prompt | self.llm
        response = chain.invoke({"context": context, "question": question})
        
        processing_time = (time.time() - start_time) * 1000
        
        return QueryResponse(
            answer=response.content,
            sources=sources,
            processing_time_ms=round(processing_time, 2)
        )
    
    def get_index_status(self) -> dict:
        """Get information about the current index status."""
        if self.vectorstore is None:
            return {
                "total_documents": 0,
                "total_chunks": 0,
                "documents": [],
                "index_ready": False
            }
        
        try:
            collection = self.vectorstore._collection
            count = collection.count()
            
            # Get unique documents from metadata
            docs_info = []
            for filename, meta in self._documents_metadata.items():
                docs_info.append({
                    "filename": filename,
                    "title": meta["title"],
                    "pages": meta.get("pages"),
                    "num_chunks": count // max(len(self._documents_metadata), 1)  # Approximate
                })
            
            return {
                "total_documents": len(self._documents_metadata),
                "total_chunks": count,
                "documents": docs_info,
                "index_ready": count > 0
            }
        except Exception:
            return {
                "total_documents": 0,
                "total_chunks": 0,
                "documents": [],
                "index_ready": False
            }


# Singleton instance
_rag_pipeline: Optional[RAGPipeline] = None


def get_rag_pipeline() -> RAGPipeline:
    """Get the singleton RAG pipeline instance."""
    global _rag_pipeline
    if _rag_pipeline is None:
        _rag_pipeline = RAGPipeline()
    return _rag_pipeline
