# Fixing Common Issues

## Issue 1: Wrong Virtual Environment

**Error:** `ModuleNotFoundError: No module named 'langchain_openai'`

**Problem:** You're using `.venv` instead of `venv`

**Solution:**
```bash
cd /Users/zachjohnson/Documents/Projects/StatehouseDemo/backend

# Use the correct virtual environment (venv, not .venv)
source venv/bin/activate

# Verify packages are installed
python -c "import langchain_openai; print('✓ Packages OK')"
```

If that fails:
```bash
# Install packages in the correct venv
pip install -r requirements.txt
```

---

## Issue 2: Missing Metadata

**Error:** `Total Documents: 0` but `Total Chunks: 23`

**Problem:** Index exists but metadata wasn't preserved

**Solution - Quick Fix:**
```bash
cd backend
source venv/bin/activate

# Delete old index and re-ingest
rm -rf data/chroma_db
python debug-index.py
```

**Or use the fix script:**
```bash
cd backend
bash fix-index.sh
```

---

## Issue 3: Slow Performance

**Problem:** Requests take 5+ seconds

**Quick Fix - Use Faster Models:**
```bash
# Edit backend/.env
LLM_MODEL=gpt-3.5-turbo          # Faster than gpt-4o-mini
TOP_K_RESULTS=3                   # Reduce from 4
```

**Or reduce answer length:**
Edit `backend/app/rag_pipeline.py`:
```python
max_tokens=512  # Instead of 1024
```

See `PERFORMANCE_OPTIMIZATION.md` for full details.

---

## Complete Fix Process

**Step 1: Use Correct Virtual Environment**
```bash
cd /Users/zachjohnson/Documents/Projects/StatehouseDemo/backend
source venv/bin/activate  # NOT .venv
```

**Step 2: Fix Index and Metadata**
```bash
# Delete corrupted index
rm -rf data/chroma_db

# Re-ingest with proper metadata
python debug-index.py
```

**Step 3: Verify Everything Works**
```bash
python verify-documents.py
```

**Step 4: Optimize Performance (Optional)**
```bash
# Edit .env for faster responses
nano .env
# Change: LLM_MODEL=gpt-3.5-turbo
# Change: TOP_K_RESULTS=3
```

---

## One-Command Fix

```bash
cd /Users/zachjohnson/Documents/Projects/StatehouseDemo/backend && \
source venv/bin/activate && \
rm -rf data/chroma_db && \
python debug-index.py && \
python verify-documents.py
```

This will:
1. Use correct venv
2. Delete old index
3. Re-ingest documents
4. Verify everything works

---

## After Fixing

**Test a query:**
```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What are the LEED requirements for municipal buildings?"}'
```

**Check index status:**
```bash
curl http://localhost:8000/index/status
```

Should show:
- `total_documents: 3` (or more)
- `total_chunks: > 0`
- `index_ready: true`
