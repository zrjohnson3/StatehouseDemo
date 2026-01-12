#!/usr/bin/env python3
"""Simple script to list all documents and their contents."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

try:
    from app.rag_pipeline import get_rag_pipeline
except ImportError as e:
    print("❌ ERROR: Missing packages. Run: source venv/bin/activate")
    sys.exit(1)

def main():
    pipeline = get_rag_pipeline()
    status = pipeline.get_index_status()
    
    print("📚 KNOWLEDGE BASE CONTENTS\n")
    print(f"Total Documents: {status['total_documents']}")
    print(f"Total Chunks: {status['total_chunks']}")
    print()
    
    if status['total_documents'] == 0:
        print("⚠️  No documents in metadata. Index may need re-ingestion.")
        print("   Run: python debug-index.py")
        return
    
    print("Documents:")
    for i, doc in enumerate(status['documents'], 1):
        print(f"\n{i}. {doc['title']}")
        print(f"   File: {doc['filename']}")
        print(f"   Chunks: ~{doc.get('num_chunks', '?')}")
    
    # Show what's actually in the vectorstore
    if pipeline.vectorstore:
        print("\n" + "=" * 60)
        print("CHUNKS IN VECTORSTORE:")
        print("=" * 60)
        
        try:
            collection = pipeline.vectorstore._collection
            results = collection.get(limit=100)
            
            if results and results.get('metadatas'):
                # Group by source
                sources = {}
                for metadata, doc_text in zip(results['metadatas'], results.get('documents', [])):
                    source = metadata.get('source_file', 'Unknown') if metadata else 'Unknown'
                    if source not in sources:
                        sources[source] = []
                    sources[source].append({
                        'text': doc_text[:100] + "..." if len(doc_text) > 100 else doc_text,
                        'page': metadata.get('page') if metadata else None
                    })
                
                for source, chunks in sources.items():
                    print(f"\n📄 {source}:")
                    print(f"   {len(chunks)} chunks shown (of total)")
                    for i, chunk in enumerate(chunks[:3], 1):  # Show first 3
                        page_info = f" (Page {chunk['page']})" if chunk['page'] else ""
                        print(f"   Chunk {i}{page_info}: {chunk['text']}")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
