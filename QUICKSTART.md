# Quick Start Guide

## Prerequisites

✅ Python 3.11 installed at `/opt/homebrew/bin/python3.11`  
✅ Node.js & Yarn installed  
✅ OpenAI API Key

---

## Backend Setup (Python FastAPI)

### 1. Navigate to backend directory
```bash
cd /Users/zachjohnson/Documents/Projects/StatehouseDemo/backend
```

### 2. Activate the virtual environment (already created with Python 3.11)
```bash
source venv/bin/activate
```

### 3. Create your .env file with your OpenAI API key
```bash
cat > .env << 'EOF'
OPENAI_API_KEY=sk-your-actual-api-key-here
EMBEDDING_MODEL=text-embedding-3-small
LLM_MODEL=gpt-4o-mini
HOST=0.0.0.0
PORT=8000
EOF
```

Replace `sk-your-actual-api-key-here` with your real OpenAI API key.

**Note**: You can change the models here:
- `LLM_MODEL` - Options: `gpt-4o-mini` (fast/cheap), `gpt-4o` (best quality), `gpt-3.5-turbo` (fastest)
- `EMBEDDING_MODEL` - Options: `text-embedding-3-small` (recommended), `text-embedding-3-large` (better quality)

### 4. Start the backend server
```bash
python -m uvicorn app.main:app --reload --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
✓ Loaded existing vector index from disk
```

**The backend is now running at http://localhost:8000**

---

## Frontend Setup (React + Vite)

### 1. Open a NEW terminal and navigate to frontend directory
```bash
cd /Users/zachjohnson/Documents/Projects/StatehouseDemo/frontend
```

### 2. Start the frontend dev server
```bash
yarn dev
```

You should see:
```
VITE v5.x.x  ready in xxx ms

➜  Local:   http://localhost:5173/
➜  Network: use --host to expose
```

**The frontend is now running at http://localhost:5173**

---

## Testing the Demo

1. Open your browser to **http://localhost:5173**
2. Click "Launch Demo" on the RAG card
3. Try one of the example questions:
   - "What are the LEED requirements for new municipal buildings in Rhode Island?"
   - "How much did the FY2025 budget allocate to K-12 education?"

---

## Stopping the Servers

**Backend**: Press `Ctrl+C` in the backend terminal  
**Frontend**: Press `Ctrl+C` in the frontend terminal

---

## Troubleshooting

### Backend won't start - "ModuleNotFoundError"
Make sure you're using Python 3.11:
```bash
cd backend
rm -rf venv
/opt/homebrew/bin/python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Frontend won't start - "command not found: yarn"
Install yarn:
```bash
npm install -g yarn
```

### Backend starts but frontend shows connection error
1. Check that backend is running on http://localhost:8000
2. Visit http://localhost:8000/health in your browser
3. You should see: `{"status":"healthy","index_ready":true,"document_count":3}`

### No documents found / Queries return "couldn't find information"
The index might be empty. Run the debug script to check and fix:
```bash
cd backend
source venv/bin/activate
python debug-index.py
```

This will show you the index status and automatically re-ingest documents if needed.

The sample documents are in `backend/data/documents/`:
- ri_climate_resilience_act_2024.txt
- ri_affordable_housing_act_2023.txt
- ri_fy2025_budget_summary.txt

**To add more documents**: Place PDFs or .txt files in `backend/data/documents/` and restart the backend (or call `/ingest` API endpoint).

---

## Next Steps

Once everything is working:
1. Add your own RI legislative documents to `backend/data/documents/`
2. Restart the backend to index new documents
3. Customize the example questions in the frontend
4. Build the Chain-of-Thought and Agentic AI sections

---

## Quick Command Reference

```bash
# Start Backend
cd /Users/zachjohnson/Documents/Projects/StatehouseDemo/backend
source venv/bin/activate
python -m uvicorn app.main:app --reload --port 8000

# Start Frontend (in new terminal)
cd /Users/zachjohnson/Documents/Projects/StatehouseDemo/frontend
yarn dev
```
