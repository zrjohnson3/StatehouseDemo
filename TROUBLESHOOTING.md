# Troubleshooting Guide

## Problem: "I couldn't find any relevant information" Responses

This usually means the vector index is empty or corrupted. Here's how to fix it:

### Step 1: Check Index Status

**Option A: Use the debug script (easiest)**
```bash
cd backend
source venv/bin/activate
python debug-index.py
```

**Option B: Check via API**
```bash
curl http://localhost:8000/index/status
```

You should see something like:
```json
{
  "total_documents": 3,
  "total_chunks": 45,
  "index_ready": true
}
```

If `total_chunks` is 0, the index is empty!

---

### Step 2: Re-Ingest Documents

**Option A: Use the debug script (auto-fixes)**
```bash
cd backend
source venv/bin/activate
python debug-index.py
```
This will automatically re-ingest if the index is empty.

**Option B: Use the API endpoint**
```bash
curl -X POST http://localhost:8000/ingest
```

**Option C: Delete and restart**
```bash
cd backend
# Delete the old index
rm -rf data/chroma_db

# Restart the backend (it will auto-ingest on startup)
python -m uvicorn app.main:app --reload --port 8000
```

---

## Where to Configure Models

Models are configured in **two places**:

### 1. Environment Variables (`.env` file) - **RECOMMENDED**

Edit `backend/.env`:
```bash
# LLM Model (for generating answers)
LLM_MODEL=gpt-4o-mini          # Options: gpt-4o-mini, gpt-4o, gpt-3.5-turbo

# Embedding Model (for document search)
EMBEDDING_MODEL=text-embedding-3-small  # Options: text-embedding-3-small, text-embedding-3-large, text-embedding-ada-002
```

### 2. Code Defaults (`backend/app/config.py`)

These are the fallback defaults if not set in `.env`:
```python
embedding_model: str = "text-embedding-3-small"
llm_model: str = "gpt-4o-mini"
```

**After changing models, restart the backend!**

---

## Adding More Documents

### Supported Formats
- **PDF files** (`.pdf`) - Automatically parsed
- **Text files** (`.txt`) - Plain text

### Where to Put Documents

Place files in: `backend/data/documents/`

```
backend/
└── data/
    └── documents/
        ├── ri_climate_resilience_act_2024.txt  ✅ (already there)
        ├── ri_affordable_housing_act_2023.txt  ✅ (already there)
        ├── ri_fy2025_budget_summary.txt        ✅ (already there)
        ├── your_new_bill.pdf                   ➕ (add your PDFs here)
        └── education_act_2024.txt              ➕ (add your text files here)
```

### How to Index New Documents

**Option 1: Restart the backend** (auto-ingests on startup)
```bash
# Press Ctrl+C to stop backend, then:
python -m uvicorn app.main:app --reload --port 8000
```

**Option 2: Use the API** (without restarting)
```bash
curl -X POST http://localhost:8000/ingest
```

**Option 3: Use the debug script**
```bash
python debug-index.py
```

---

## Finding RI Legislative Documents

### Good Sources for RI Documents:

1. **Rhode Island General Assembly**
   - https://www.rilegislature.gov/
   - Bills, Acts, and Resolutions
   - Download as PDF

2. **Rhode Island State Laws**
   - https://webserver.rilin.state.ri.us/Statutes/
   - Full text of RI General Laws

3. **State Budget Documents**
   - Office of Management and Budget
   - Annual budget summaries

4. **Education Bills**
   - Search for "education" on the General Assembly site
   - Download relevant bills as PDFs

### Tips for Best Results:

- **Use complete documents** - Full bills work better than excerpts
- **Clean PDFs** - Scanned PDFs (images) won't work well. Use text-based PDFs.
- **Relevant topics** - Focus on areas you want to demo (education, housing, climate, etc.)
- **Recent documents** - 2023-2025 bills are most relevant

---

## Testing Your Setup

### 1. Check Documents Are Loaded
```bash
curl http://localhost:8000/index/status
```

Should show `"total_chunks": > 0`

### 2. Test a Query
```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What are the LEED requirements for municipal buildings?"}'
```

### 3. Try Example Questions

These should work with the sample documents:

✅ **"What are the LEED requirements for new municipal buildings in Rhode Island?"**
   - Should reference Climate Resilience Act, Section 4

✅ **"How much did the FY2025 budget allocate to K-12 education?"**
   - Should reference Budget Summary ($1.47 billion)

✅ **"What are the eligibility requirements for the Rhode Island Housing Tax Credit?"**
   - Should reference Affordable Housing Act, Section 5

---

## Common Issues

### Issue: "Index loaded but queries return nothing"

**Solution**: The index might be corrupted or created with different embeddings. Delete and re-ingest:
```bash
cd backend
rm -rf data/chroma_db
python debug-index.py
```

### Issue: "401 Unauthorized" errors

**Solution**: Your OpenAI API key is missing or invalid. Check `backend/.env`:
```bash
cat backend/.env
# Should show: OPENAI_API_KEY=sk-...
```

### Issue: "No documents found"

**Solution**: Check that documents exist:
```bash
ls -la backend/data/documents/
# Should show .txt files
```

### Issue: "ModuleNotFoundError" when running debug script

**Solution**: Make sure you're in the virtual environment:
```bash
cd backend
source venv/bin/activate
python debug-index.py
```

---

## Model Recommendations

### For Demos (Fast & Cheap):
```
LLM_MODEL=gpt-4o-mini
EMBEDDING_MODEL=text-embedding-3-small
```

### For Best Quality (Slower & More Expensive):
```
LLM_MODEL=gpt-4o
EMBEDDING_MODEL=text-embedding-3-large
```

### For Speed (Lower Quality):
```
LLM_MODEL=gpt-3.5-turbo
EMBEDDING_MODEL=text-embedding-ada-002
```

---

## Next Steps

1. ✅ Fix the empty index (use `debug-index.py`)
2. ✅ Add your RI legislative documents to `backend/data/documents/`
3. ✅ Re-ingest documents (restart backend or use API)
4. ✅ Test with example questions
5. ✅ Customize models in `.env` if needed
