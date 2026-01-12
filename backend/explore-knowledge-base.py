#!/usr/bin/env python3
"""Explore and analyze the knowledge base contents."""
import sys
from pathlib import Path
from collections import Counter
import re

sys.path.insert(0, str(Path(__file__).parent))

try:
    from app.rag_pipeline import get_rag_pipeline
except ImportError as e:
    print("❌ ERROR: Missing required packages!")
    print(f"   {e}")
    print("\nSolution: cd backend && source venv/bin/activate")
    sys.exit(1)

def print_section(title):
    """Print a formatted section header."""
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)

def explore_documents(pipeline):
    """Show what documents are in the knowledge base."""
    print_section("📚 DOCUMENTS IN KNOWLEDGE BASE")
    
    status = pipeline.get_index_status()
    
    if status['total_documents'] == 0:
        print("⚠️  No documents found in metadata")
        print("   The index may need to be re-ingested")
        return
    
    print(f"Total Documents: {status['total_documents']}")
    print(f"Total Chunks: {status['total_chunks']}")
    print(f"Average Chunks per Document: {status['total_chunks'] // max(status['total_documents'], 1)}")
    print()
    
    print("Document Details:")
    for i, doc in enumerate(status['documents'], 1):
        print(f"\n{i}. {doc['title']}")
        print(f"   Filename: {doc['filename']}")
        print(f"   Chunks: ~{doc.get('num_chunks', '?')}")
        if doc.get('pages'):
            print(f"   Pages: {doc['pages']}")

def explore_chunks(pipeline, num_samples=5):
    """Show sample chunks from the knowledge base."""
    print_section("📄 SAMPLE DOCUMENT CHUNKS")
    
    if pipeline.vectorstore is None:
        print("❌ No vectorstore loaded")
        return
    
    try:
        # Get some random chunks
        collection = pipeline.vectorstore._collection
        results = collection.get(limit=num_samples)
        
        if not results or not results.get('ids'):
            print("⚠️  No chunks found")
            return
        
        ids = results['ids']
        metadatas = results.get('metadatas', [])
        documents = results.get('documents', [])
        
        print(f"Showing {len(ids)} sample chunks:\n")
        
        for i, (chunk_id, metadata, doc_text) in enumerate(zip(ids, metadatas, documents), 1):
            source = metadata.get('source_file', 'Unknown') if metadata else 'Unknown'
            title = metadata.get('title', source) if metadata else source
            page = metadata.get('page', '?') if metadata else '?'
            
            print(f"Chunk {i} (ID: {chunk_id[:8]}...)")
            print(f"  Source: {title}")
            if page != '?':
                print(f"  Page: {page}")
            print(f"  Preview: {doc_text[:200]}...")
            print()
            
    except Exception as e:
        print(f"❌ Error retrieving chunks: {e}")

def analyze_topics(pipeline, num_chunks=50):
    """Analyze topics and keywords in the knowledge base."""
    print_section("🔍 TOPIC ANALYSIS")
    
    if pipeline.vectorstore is None:
        print("❌ No vectorstore loaded")
        return
    
    try:
        collection = pipeline.vectorstore._collection
        results = collection.get(limit=num_chunks)
        
        if not results or not results.get('documents'):
            print("⚠️  No chunks found")
            return
        
        all_text = " ".join(results['documents'])
        
        # Extract keywords (simple approach)
        words = re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b', all_text)
        word_freq = Counter(words)
        
        print("Most Common Terms (Capitalized):")
        for word, count in word_freq.most_common(20):
            if len(word) > 3:  # Filter short words
                print(f"  {word}: {count}")
        
        # Extract section numbers
        sections = re.findall(r'Section\s+[\d\.]+', all_text)
        if sections:
            print("\nSection References Found:")
            unique_sections = sorted(set(sections))[:15]
            for section in unique_sections:
                print(f"  {section}")
        
        # Extract dollar amounts
        amounts = re.findall(r'\$[\d,]+(?:\s+[mb]illion)?', all_text, re.IGNORECASE)
        if amounts:
            print("\nFinancial Amounts Mentioned:")
            unique_amounts = sorted(set(amounts))[:10]
            for amount in unique_amounts:
                print(f"  {amount}")
        
    except Exception as e:
        print(f"❌ Error analyzing topics: {e}")

def search_keywords(pipeline, keywords):
    """Search for specific keywords in the knowledge base."""
    print_section(f"🔎 SEARCHING FOR: {', '.join(keywords)}")
    
    if pipeline.vectorstore is None:
        print("❌ No vectorstore loaded")
        return
    
    try:
        collection = pipeline.vectorstore._collection
        results = collection.get()
        
        if not results or not results.get('documents'):
            print("⚠️  No chunks found")
            return
        
        documents = results['documents']
        metadatas = results.get('metadatas', [])
        
        matches = []
        for i, (doc_text, metadata) in enumerate(zip(documents, metadatas)):
            doc_lower = doc_text.lower()
            found_keywords = [kw for kw in keywords if kw.lower() in doc_lower]
            
            if found_keywords:
                source = metadata.get('title', 'Unknown') if metadata else 'Unknown'
                matches.append({
                    'chunk_id': i,
                    'source': source,
                    'keywords': found_keywords,
                    'preview': doc_text[:150]
                })
        
        if matches:
            print(f"Found {len(matches)} chunks containing keywords:\n")
            for match in matches[:10]:  # Show first 10
                print(f"Source: {match['source']}")
                print(f"Keywords found: {', '.join(match['keywords'])}")
                print(f"Preview: {match['preview']}...")
                print()
        else:
            print("No chunks found containing these keywords")
            
    except Exception as e:
        print(f"❌ Error searching: {e}")

def test_sample_queries(pipeline):
    """Test some sample queries to show what the system can answer."""
    print_section("🧪 SAMPLE QUERY TESTS")
    
    test_queries = [
        "What are LEED requirements?",
        "How much for education?",
        "What is affordable housing?",
        "Climate resilience",
    ]
    
    for query in test_queries:
        print(f"\nQuery: '{query}'")
        try:
            response = pipeline.query(query, top_k=2)
            
            if "couldn't find" in response.answer.lower():
                print("  ❌ No answer found")
            else:
                print(f"  ✅ Answer found ({len(response.sources)} sources)")
                print(f"  Preview: {response.answer[:100]}...")
                print(f"  Sources: {', '.join([s.title for s in response.sources])}")
        except Exception as e:
            print(f"  ❌ Error: {e}")

def show_statistics(pipeline):
    """Show overall statistics about the knowledge base."""
    print_section("📊 KNOWLEDGE BASE STATISTICS")
    
    status = pipeline.get_index_status()
    
    print(f"Index Status: {'✅ Ready' if status['index_ready'] else '❌ Not Ready'}")
    print(f"Total Documents: {status['total_documents']}")
    print(f"Total Chunks: {status['total_chunks']}")
    
    if status['total_chunks'] > 0:
        avg_chunks = status['total_chunks'] / max(status['total_documents'], 1)
        print(f"Average Chunks per Document: {avg_chunks:.1f}")
        
        # Estimate total words
        if pipeline.vectorstore:
            try:
                collection = pipeline.vectorstore._collection
                sample = collection.get(limit=10)
                if sample and sample.get('documents'):
                    avg_words = sum(len(doc.split()) for doc in sample['documents']) / len(sample['documents'])
                    total_words = avg_words * status['total_chunks']
                    print(f"Estimated Total Words: ~{int(total_words):,}")
            except:
                pass

def main():
    """Main exploration interface."""
    print("\n" + "=" * 70)
    print("🔍 KNOWLEDGE BASE EXPLORER")
    print("=" * 70)
    
    pipeline = get_rag_pipeline()
    
    if pipeline.vectorstore is None:
        print("\n❌ No knowledge base loaded!")
        print("   Run: python debug-index.py")
        return
    
    # Show all information
    show_statistics(pipeline)
    explore_documents(pipeline)
    explore_chunks(pipeline, num_samples=5)
    analyze_topics(pipeline)
    test_sample_queries(pipeline)
    
    # Interactive search
    print_section("💡 INTERACTIVE SEARCH")
    print("To search for specific topics, run:")
    print("  python explore-knowledge-base.py --search 'keyword1' 'keyword2'")
    print()
    print("Or test a query:")
    print("  python explore-knowledge-base.py --query 'your question here'")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Explore the knowledge base")
    parser.add_argument('--search', nargs='+', help='Search for keywords')
    parser.add_argument('--query', help='Test a query')
    
    args = parser.parse_args()
    
    pipeline = get_rag_pipeline()
    
    if args.search:
        search_keywords(pipeline, args.search)
    elif args.query:
        print_section(f"🧪 TESTING QUERY: {args.query}")
        try:
            response = pipeline.query(args.query)
            print(f"\nAnswer:\n{response.answer}\n")
            print(f"Sources ({len(response.sources)}):")
            for i, source in enumerate(response.sources, 1):
                print(f"  {i}. {source.title}")
                if source.page:
                    print(f"     Page {source.page}")
                print(f"     Preview: {source.snippet[:100]}...")
        except Exception as e:
            print(f"❌ Error: {e}")
    else:
        main()
