#!/usr/bin/env python3
"""Debug script to check index status and re-ingest documents if needed."""
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from app.rag_pipeline import get_rag_pipeline

def main():
    pipeline = get_rag_pipeline()
    
    print("=" * 60)
    print("RI Statehouse AI Demo - Index Debug Tool")
    print("=" * 60)
    print()
    
    # Check index status
    status = pipeline.get_index_status()
    
    print("📊 Current Index Status:")
    print(f"  - Total Documents: {status['total_documents']}")
    print(f"  - Total Chunks: {status['total_chunks']}")
    print(f"  - Index Ready: {status['index_ready']}")
    print()
    
    if status['total_chunks'] == 0:
        print("⚠️  Index is EMPTY! Re-ingesting documents...")
        print()
        
        docs_path = Path("./data/documents")
        if not docs_path.exists():
            print(f"❌ Documents directory not found: {docs_path}")
            return
        
        # List available documents
        txt_files = list(docs_path.glob("*.txt"))
        pdf_files = list(docs_path.glob("*.pdf"))
        
        print(f"📄 Found {len(txt_files)} text files and {len(pdf_files)} PDF files")
        for f in txt_files + pdf_files:
            print(f"   - {f.name}")
        print()
        
        try:
            num_chunks = pipeline.ingest_documents(str(docs_path))
            print(f"✅ Successfully ingested {num_chunks} chunks!")
            print()
            
            # Check status again
            status = pipeline.get_index_status()
            print("📊 Updated Index Status:")
            print(f"  - Total Documents: {status['total_documents']}")
            print(f"  - Total Chunks: {status['total_chunks']}")
            print(f"  - Index Ready: {status['index_ready']}")
        except Exception as e:
            print(f"❌ Error ingesting documents: {e}")
            import traceback
            traceback.print_exc()
    else:
        print("✅ Index has data!")
        print()
        print("📄 Indexed Documents:")
        for doc in status['documents']:
            print(f"   - {doc['title']} ({doc.get('num_chunks', '?')} chunks)")
    
    print()
    print("=" * 60)

if __name__ == "__main__":
    main()
