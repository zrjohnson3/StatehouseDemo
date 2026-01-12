#!/usr/bin/env python3
"""Verify document ingestion and test query accuracy."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

# Check if we can import required modules
try:
    from app.rag_pipeline import get_rag_pipeline
except ImportError as e:
    print("❌ ERROR: Missing required packages!")
    print(f"   {e}")
    print()
    print("Solution:")
    print("   1. Make sure you're using the correct virtual environment:")
    print("      cd backend")
    print("      source venv/bin/activate  # Use 'venv', NOT '.venv'")
    print()
    print("   2. If venv doesn't exist, create it:")
    print("      /opt/homebrew/bin/python3.11 -m venv venv")
    print("      source venv/bin/activate")
    print("      pip install -r requirements.txt")
    print()
    sys.exit(1)

# Test questions that should have answers in the sample documents
TEST_QUESTIONS = [
    {
        "question": "What are the LEED requirements for new municipal buildings in Rhode Island?",
        "expected_keywords": ["LEED", "Silver", "municipal", "Section 4"],
        "expected_source": "Climate Resilience Act"
    },
    {
        "question": "How much did the FY2025 budget allocate to K-12 education?",
        "expected_keywords": ["1.47", "billion", "K-12", "education"],
        "expected_source": "Budget"
    },
    {
        "question": "What are the eligibility requirements for the Rhode Island Housing Tax Credit?",
        "expected_keywords": ["80%", "area median income", "primary residence", "Section 5"],
        "expected_source": "Affordable Housing"
    },
    {
        "question": "What is the maximum grant amount for municipal climate resilience projects?",
        "expected_keywords": ["2,000,000", "million", "municipality"],
        "expected_source": "Climate"
    }
]

def verify_index():
    """Check if index has data."""
    print("=" * 70)
    print("DOCUMENT VERIFICATION AND ACCURACY TEST")
    print("=" * 70)
    print()
    
    pipeline = get_rag_pipeline()
    status = pipeline.get_index_status()
    
    print("📊 Index Status:")
    print(f"   Total Documents: {status['total_documents']}")
    print(f"   Total Chunks: {status['total_chunks']}")
    print(f"   Index Ready: {status['index_ready']}")
    print()
    
    if status['total_chunks'] == 0:
        print("❌ ERROR: Index is empty!")
        print("   Run: python debug-index.py")
        return False
    
    if status['total_documents'] == 0 and status['total_chunks'] > 0:
        print("⚠️  WARNING: Index has chunks but no document metadata")
        print("   This means the index was created but metadata wasn't preserved")
        print()
        print("   Fix: Re-ingest documents to restore metadata")
        print("   Run: python debug-index.py")
        print("   Or: rm -rf data/chroma_db && python debug-index.py")
        return False
    
    print("📄 Indexed Documents:")
    for doc in status['documents']:
        print(f"   ✓ {doc['title']} ({doc.get('num_chunks', '?')} chunks)")
    print()
    
    return True

def test_query(pipeline, test_case):
    """Test a single query and verify accuracy."""
    print(f"❓ Question: {test_case['question']}")
    
    try:
        response = pipeline.query(test_case['question'])
        
        # Check if answer was found
        if "couldn't find" in response.answer.lower() or "don't have" in response.answer.lower():
            print(f"   ❌ No answer found")
            return False
        
        # Check for expected keywords
        answer_lower = response.answer.lower()
        found_keywords = []
        missing_keywords = []
        
        for keyword in test_case['expected_keywords']:
            if keyword.lower() in answer_lower:
                found_keywords.append(keyword)
            else:
                missing_keywords.append(keyword)
        
        # Check for expected source
        sources_text = " ".join([s.title for s in response.sources]).lower()
        has_expected_source = test_case['expected_source'].lower() in sources_text
        
        # Print results
        print(f"   ⏱️  Processing time: {response.processing_time_ms:.0f}ms")
        print(f"   📚 Sources found: {len(response.sources)}")
        
        if found_keywords:
            print(f"   ✅ Found keywords: {', '.join(found_keywords)}")
        
        if missing_keywords:
            print(f"   ⚠️  Missing keywords: {', '.join(missing_keywords)}")
        
        if has_expected_source:
            print(f"   ✅ Expected source found: {test_case['expected_source']}")
        else:
            print(f"   ⚠️  Expected source not found: {test_case['expected_source']}")
        
        # Show answer preview
        answer_preview = response.answer[:150] + "..." if len(response.answer) > 150 else response.answer
        print(f"   💬 Answer preview: {answer_preview}")
        
        # Overall assessment
        if len(found_keywords) >= len(test_case['expected_keywords']) * 0.6 and has_expected_source:
            print(f"   ✅ PASS - Answer appears accurate")
            return True
        else:
            print(f"   ⚠️  PARTIAL - Answer may need verification")
            return None
        
    except Exception as e:
        print(f"   ❌ ERROR: {e}")
        return False
    
    print()

def run_accuracy_tests():
    """Run all accuracy tests."""
    print("=" * 70)
    print("ACCURACY TESTS")
    print("=" * 70)
    print()
    
    pipeline = get_rag_pipeline()
    
    if pipeline.vectorstore is None:
        print("❌ Cannot run tests - index is not loaded")
        return
    
    results = {
        "passed": 0,
        "partial": 0,
        "failed": 0
    }
    
    for i, test_case in enumerate(TEST_QUESTIONS, 1):
        print(f"\nTest {i}/{len(TEST_QUESTIONS)}:")
        result = test_query(pipeline, test_case)
        
        if result is True:
            results["passed"] += 1
        elif result is None:
            results["partial"] += 1
        else:
            results["failed"] += 1
        
        print("-" * 70)
    
    # Summary
    print()
    print("=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    print(f"✅ Passed: {results['passed']}/{len(TEST_QUESTIONS)}")
    print(f"⚠️  Partial: {results['partial']}/{len(TEST_QUESTIONS)}")
    print(f"❌ Failed: {results['failed']}/{len(TEST_QUESTIONS)}")
    print()
    
    if results['passed'] == len(TEST_QUESTIONS):
        print("🎉 All tests passed! System is ready for presentation.")
    elif results['passed'] + results['partial'] == len(TEST_QUESTIONS):
        print("✅ System is mostly working. Review partial results.")
    else:
        print("⚠️  Some tests failed. Review document ingestion and indexing.")

def main():
    """Main verification process."""
    # Step 1: Verify index
    if not verify_index():
        print("\n❌ Cannot proceed with accuracy tests - fix index first")
        return
    
    print()
    
    # Step 2: Run accuracy tests
    run_accuracy_tests()
    
    print()
    print("=" * 70)
    print("RECOMMENDATIONS")
    print("=" * 70)
    print()
    print("Before your presentation:")
    print("1. ✅ Verify all test questions return accurate answers")
    print("2. ✅ Check that source citations are correct")
    print("3. ✅ Test your specific demo questions")
    print("4. ✅ Verify documents are complete and up-to-date")
    print("5. ✅ Have backup screenshots/videos ready")
    print()

if __name__ == "__main__":
    main()
