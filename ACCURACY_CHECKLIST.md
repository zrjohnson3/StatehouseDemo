# Accuracy Checklist - Pre-Presentation Verification

Use this checklist to ensure your RAG system is accurate and ready for the State Senate presentation.

---

## Pre-Presentation Checklist

### 1. Document Verification

- [ ] **Documents are indexed**
  ```bash
  cd backend
  source venv/bin/activate
  python verify-documents.py
  ```
  Should show: `Total Chunks: > 0`

- [ ] **All expected documents are present**
  - Climate Resilience Act 2024
  - Affordable Housing Act 2023
  - FY2025 Budget Summary
  - Any additional documents you added

- [ ] **Documents are complete**
  - Full bills/acts, not just summaries
  - All sections included
  - No corrupted text

### 2. Accuracy Testing

- [ ] **Run verification script**
  ```bash
  python verify-documents.py
  ```
  All tests should pass or be partial (not failed)

- [ ] **Test your demo questions**
  - Try each question you plan to ask during presentation
  - Verify answers are accurate
  - Check that sources are cited correctly

- [ ] **Test edge cases**
  - Questions outside knowledge base (should say "I don't know")
  - Ambiguous questions (should retrieve multiple sources)
  - Very specific questions (should cite exact sections)

### 3. Source Citation Verification

- [ ] **Answers include source citations**
  - Every answer should reference a document
  - Source panel shows actual document text

- [ ] **Citations are accurate**
  - Manually verify 2-3 answers against source documents
  - Check that quoted text matches source documents

- [ ] **Multiple sources when relevant**
  - Questions spanning multiple documents show all relevant sources

### 4. Performance Check

- [ ] **Response time is acceptable**
  - Answers return in < 5 seconds
  - Pipeline visualization completes smoothly

- [ ] **No errors in backend logs**
  - Check for any error messages
  - Verify API calls are successful

### 5. Configuration Verification

- [ ] **Models are configured correctly**
  ```bash
  cat backend/.env
  ```
  Should show:
  - `OPENAI_API_KEY=sk-...` (valid key)
  - `LLM_MODEL=gpt-4o-mini` (or your choice)
  - `EMBEDDING_MODEL=text-embedding-3-small` (or your choice)

- [ ] **Settings are appropriate**
  - Chunk size: 1000 (or adjusted for your documents)
  - Top K results: 4 (or adjusted for coverage)
  - Temperature: 0.1 (for factual responses)

### 6. Presentation Preparation

- [ ] **Demo questions are prepared**
  - 3-5 questions that showcase the system well
  - Questions you know have answers in the documents
  - Mix of specific and general questions

- [ ] **Backup materials ready**
  - Screenshots of successful queries
  - Video recording of demo (optional)
  - Printed source documents for verification

- [ ] **Presentation script reviewed**
  - Know your talking points
  - Understand how to explain each step
  - Prepared for common questions

---

## Quick Verification Commands

### Check Index Status
```bash
curl http://localhost:8000/index/status
```

### Run Full Verification
```bash
cd backend
source venv/bin/activate
python verify-documents.py
```

### Test a Specific Question
```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "Your question here"}'
```

### Re-Ingest Documents (if needed)
```bash
python debug-index.py
```

---

## Common Issues and Fixes

### Issue: Tests Fail - "No answer found"

**Possible causes:**
- Documents not properly indexed
- Question doesn't match document content
- Index is corrupted

**Fix:**
```bash
# Re-index documents
rm -rf data/chroma_db
python debug-index.py
```

### Issue: Answers Missing Expected Keywords

**Possible causes:**
- Documents don't contain that information
- Chunking split information across chunks
- Retrieval didn't find relevant chunks

**Fix:**
- Verify documents contain the information
- Increase `top_k_results` to 5-6
- Increase `chunk_size` to 1500

### Issue: Wrong Sources Cited

**Possible causes:**
- Similar content in multiple documents
- Retrieval found less relevant documents

**Fix:**
- Manually verify answer accuracy
- Check if multiple sources are relevant
- Consider improving document organization

---

## Final Pre-Presentation Steps

1. **24 hours before:**
   - Run full verification
   - Test all demo questions
   - Fix any issues

2. **Day of presentation:**
   - Start backend and verify it's running
   - Test one question to confirm everything works
   - Have backup plan ready

3. **During presentation:**
   - Start with a question you know works
   - If something fails, explain what should happen
   - Have screenshots ready as backup

---

## Success Criteria

Your system is ready when:

✅ All verification tests pass  
✅ Demo questions return accurate, cited answers  
✅ Response time is under 5 seconds  
✅ Sources are verifiable in original documents  
✅ System handles "I don't know" gracefully  

---

## Questions to Test

**These should work with sample documents:**

1. "What are the LEED requirements for new municipal buildings?"
   - Should cite Climate Resilience Act, Section 4

2. "How much did the FY2025 budget allocate to K-12 education?"
   - Should cite Budget Summary with $1.47 billion

3. "What are the eligibility requirements for the Housing Tax Credit?"
   - Should cite Affordable Housing Act, Section 5

4. "What is the Climate Resilience Fund?"
   - Should cite Climate Resilience Act, Section 5

5. "What is the capital of Rhode Island?"
   - Should say it doesn't have that information

---

## Remember

- **Transparency is key** - Show sources, admit limitations
- **Accuracy over speed** - Better to be right than fast
- **Human verification** - Always verify critical information
- **Honest about errors** - Acknowledge when system doesn't know
