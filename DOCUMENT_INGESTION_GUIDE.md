# Document Ingestion Guide - Building an Accurate Knowledge Base

## Overview

This guide covers how to properly ingest Rhode Island legislative documents into the RAG system to ensure accurate, reliable answers for your State Senate presentation.

---

## Step-by-Step Ingestion Process

### Step 1: Prepare Your Documents

**Supported Formats:**
- ✅ **PDF files** (`.pdf`) - Text-based PDFs work best
- ✅ **Text files** (`.txt`) - Plain text documents
- ⚠️ **Scanned PDFs** - May need OCR conversion first

**Best Practices:**
1. **Use official sources** - Download directly from RI General Assembly website
2. **Complete documents** - Full bills/acts work better than excerpts
3. **Clean formatting** - Well-structured documents index better
4. **Recent documents** - 2023-2025 bills are most relevant

### Step 2: Organize Documents

Place all documents in:
```
backend/data/documents/
```

**Recommended naming:**
- `ri_climate_resilience_act_2024.pdf`
- `ri_education_budget_2025.pdf`
- `ri_affordable_housing_act_2023.txt`

**Avoid:**
- Spaces in filenames (use underscores)
- Special characters
- Very long filenames

### Step 3: Verify Document Quality

**Before ingesting, check:**

1. **PDFs are text-based** (not scanned images)
   - Try selecting text in the PDF
   - If you can't select text, it's a scanned image (needs OCR)

2. **Documents are complete**
   - Full bills, not just summaries
   - Include all sections and appendices

3. **Text is readable**
   - No corrupted characters
   - Proper encoding (UTF-8)

### Step 4: Ingest Documents

**Option A: Automatic (on backend startup)**
```bash
# Just restart the backend - it auto-ingests on startup
cd backend
source venv/bin/activate
python -m uvicorn app.main:app --reload --port 8000
```

**Option B: Manual (using debug script)**
```bash
cd backend
source venv/bin/activate
python debug-index.py
```

**Option C: API endpoint (without restart)**
```bash
curl -X POST http://localhost:8000/ingest
```

### Step 5: Verify Ingestion

**Check index status:**
```bash
curl http://localhost:8000/index/status
```

**Or use the debug script:**
```bash
python debug-index.py
```

**Expected output:**
```json
{
  "total_documents": 5,
  "total_chunks": 127,
  "index_ready": true,
  "documents": [
    {
      "filename": "ri_climate_resilience_act_2024.txt",
      "title": "Ri Climate Resilience Act 2024",
      "num_chunks": 25
    }
  ]
}
```

---

## Improving Accuracy

### 1. Document Selection Strategy

**Priority Documents for Demo:**
- ✅ **High-profile bills** - Recent, well-known legislation
- ✅ **Budget documents** - Clear, factual data
- ✅ **Education bills** - Relevant to CoT demo
- ✅ **Housing/climate acts** - Current policy focus

**Avoid:**
- ❌ Draft bills (may have errors)
- ❌ Very old documents (outdated information)
- ❌ Incomplete documents (missing sections)

### 2. Chunking Configuration

**Current settings** (in `backend/app/config.py`):
```python
chunk_size: int = 1000        # Characters per chunk
chunk_overlap: int = 200      # Overlap between chunks
```

**When to adjust:**
- **Larger chunks (1500-2000)** - For complex legal documents
- **Smaller chunks (500-800)** - For dense technical content
- **More overlap (300-400)** - When context is critical

**To change:** Edit `backend/app/config.py` or add to `.env`:
```bash
CHUNK_SIZE=1500
CHUNK_OVERLAP=300
```

### 3. Retrieval Settings

**Current settings:**
```python
top_k_results: int = 4  # Number of document chunks to retrieve
```

**Adjusting for accuracy:**
- **More results (5-7)** - Better coverage, but slower
- **Fewer results (2-3)** - Faster, but may miss relevant info

**To change:** Edit `backend/app/config.py` or add to `.env`:
```bash
TOP_K_RESULTS=5
```

### 4. Model Selection for Accuracy

**Recommended for maximum accuracy:**
```bash
# In backend/.env
LLM_MODEL=gpt-4o              # Best reasoning, most accurate
EMBEDDING_MODEL=text-embedding-3-large  # Better semantic understanding
```

**Balance (speed + accuracy):**
```bash
LLM_MODEL=gpt-4o-mini         # Good accuracy, faster
EMBEDDING_MODEL=text-embedding-3-small  # Fast, good quality
```

### 5. Prompt Engineering

**Current system prompt** (in `backend/app/rag_pipeline.py`):
- Instructs model to cite sources
- Tells it to say "I don't know" if information isn't available
- Emphasizes accuracy over creativity

**You can customize this** for your specific use case.

---

## Quality Assurance Checklist

Before your presentation, verify:

- [ ] **Documents are indexed** - Check `/index/status` shows chunks > 0
- [ ] **Test queries work** - Try all your demo questions
- [ ] **Sources are cited** - Answers include document references
- [ ] **Answers are accurate** - Manually verify against source documents
- [ ] **Edge cases handled** - Test questions outside the knowledge base
- [ ] **Performance is acceptable** - Answers return in < 5 seconds

### Testing Queries

**Test these to verify accuracy:**

1. **Specific fact retrieval:**
   - "What does Section 4 of the Climate Act require?"
   - Should cite exact section

2. **Numerical data:**
   - "How much funding for K-12 education in FY2025?"
   - Should give exact number with source

3. **Multi-document synthesis:**
   - "What are the housing and climate policies from 2023-2024?"
   - Should pull from multiple documents

4. **Out-of-scope handling:**
   - "What is the capital of Rhode Island?"
   - Should say it doesn't have that information

---

## Troubleshooting Ingestion Issues

### Issue: Documents not appearing in index

**Check:**
1. Files are in `backend/data/documents/`
2. Files have correct extensions (`.pdf` or `.txt`)
3. Backend has read permissions
4. No errors in backend logs

**Fix:**
```bash
# Re-run ingestion
python debug-index.py
```

### Issue: Poor answer quality

**Possible causes:**
1. Documents are too short or incomplete
2. Chunks are too small (losing context)
3. Not enough relevant documents
4. Model needs better configuration

**Fix:**
- Add more complete documents
- Increase `chunk_size` to 1500
- Use `gpt-4o` instead of `gpt-4o-mini`
- Increase `top_k_results` to 5-6

### Issue: Scanned PDFs not working

**Solution:** Convert to text first:
```bash
# Install OCR tool
pip install pytesseract pdf2image

# Or use online OCR service
# Or manually type out key sections
```

---

## Recommended Document Sources

### Rhode Island General Assembly
- **URL:** https://www.rilegislature.gov/
- **What to get:** Bills, Acts, Resolutions (2023-2025)
- **Format:** PDF downloads available

### Rhode Island State Laws
- **URL:** https://webserver.rilin.state.ri.us/Statutes/
- **What to get:** Relevant General Laws sections
- **Format:** Can copy as text

### Office of Management and Budget
- **What to get:** Annual budget summaries
- **Format:** PDF reports

### Department of Education
- **What to get:** Education policy documents
- **Format:** PDF or text

---

## Best Practices Summary

1. ✅ **Use official sources** - Always prefer government websites
2. ✅ **Complete documents** - Full bills, not summaries
3. ✅ **Recent documents** - 2023-2025 for relevance
4. ✅ **Test thoroughly** - Verify answers before presentation
5. ✅ **Monitor quality** - Check source citations are accurate
6. ✅ **Have backups** - Keep original documents accessible
7. ✅ **Document your sources** - Note which documents you used

---

## Next Steps

1. **Gather documents** - Download 5-10 relevant RI legislative documents
2. **Organize files** - Place in `backend/data/documents/`
3. **Ingest documents** - Run `python debug-index.py`
4. **Test queries** - Verify answers are accurate
5. **Fine-tune settings** - Adjust chunk size, model, etc. as needed
6. **Prepare demo questions** - Choose questions that showcase the system well

---

## Quick Reference

```bash
# Check what's indexed
curl http://localhost:8000/index/status

# Re-ingest all documents
python debug-index.py

# Test a query
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "Your test question here"}'
```
