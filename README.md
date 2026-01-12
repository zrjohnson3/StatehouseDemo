# Rhode Island Statehouse AI Demo

Interactive demonstrations of AI capabilities for the Rhode Island State Senate Committee. This application showcases three key AI technologies:

1. **RAG (Retrieval-Augmented Generation)** - Ask questions about RI legislation with cited sources
2. **Chain of Thought Prompting** - Watch AI reason step-by-step through complex problems
3. **Agentic AI** - See AI agents use tools to complete multi-step tasks

## Quick Start

### Prerequisites

- Python 3.11 (recommended) - see troubleshooting if you have issues
- Node.js 18+
- Yarn
- OpenAI API key

### Backend Setup

```bash
cd backend

# Create virtual environment with Python 3.11
/opt/homebrew/bin/python3.11 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment (create .env file)
echo "OPENAI_API_KEY=sk-your-api-key-here" > .env

# Run the server
python -m uvicorn app.main:app --reload --port 8000
```

### Frontend Setup

```bash
cd frontend

# Install dependencies
yarn

# Run the development server
yarn dev
```

Visit `http://localhost:5173` to see the demo.

## Project Structure

```
StatehouseDemo/
├── backend/
│   ├── app/
│   │   ├── main.py          # FastAPI application
│   │   ├── rag_pipeline.py  # RAG logic with LangChain
│   │   ├── models.py        # Pydantic schemas
│   │   └── config.py        # Settings management
│   ├── data/
│   │   └── documents/       # Place RI legislative PDFs/texts here
│   ├── venv/                # Python virtual environment
│   └── requirements.txt
│
├── frontend/                # React + Vite + TypeScript
│   ├── src/
│   │   ├── components/      # Shared components (Navigation)
│   │   ├── pages/           # Page components (Home, RAG, etc.)
│   │   ├── App.tsx          # Main app with routing
│   │   └── main.tsx         # Entry point
│   ├── package.json
│   └── vite.config.ts
│
└── README.md
```

## Sample Documents

The backend includes sample Rhode Island legislative documents for demonstration:

- **RI Climate Resilience Act 2024** - Environmental legislation
- **RI Affordable Housing Act 2023** - Housing policy
- **RI FY2025 Budget Summary** - State budget overview

You can add more PDFs or text files to `backend/data/documents/` and restart the server to index them.

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/ask` | POST | Submit a question, get an answer with sources |
| `/health` | GET | Health check and index status |
| `/index/status` | GET | Detailed index information |
| `/ingest` | POST | Trigger document ingestion |
| `/demo/pipeline-steps` | GET | RAG pipeline step descriptions |

## Environment Variables

### Backend (.env)

```
OPENAI_API_KEY=sk-...        # Required: Your OpenAI API key
EMBEDDING_MODEL=text-embedding-3-small
LLM_MODEL=gpt-4o-mini
HOST=0.0.0.0
PORT=8000
```

### Frontend (.env - optional)

```
VITE_API_URL=http://localhost:8000
```

## Troubleshooting

### Python Version Issues

If you see errors about `onnxruntime` or other packages not being found, you're likely on Python 3.14 which is too new. Use Python 3.11:

```bash
# Check available Python versions
ls /opt/homebrew/bin/python*

# Use Python 3.11 specifically
/opt/homebrew/bin/python3.11 -m venv venv
```

### CORS Issues

The backend is configured to allow requests from `localhost:3000`, `localhost:3001`, and `localhost:5173`. If you're running on a different port, update `app/main.py`.

## Demo Tips for the Statehouse

1. **Pre-load questions**: The frontend includes example questions that work well with the sample documents
2. **Highlight the sources panel**: Show how every answer cites specific documents
3. **Explain the pipeline visualization**: Walk through each step as it animates
4. **Try an unanswerable question**: Demonstrate how the AI admits when it doesn't have information

## Tech Stack

- **Frontend**: React 18, Vite, TypeScript, React Router, Framer Motion, Lucide Icons
- **Backend**: FastAPI, LangChain, ChromaDB, OpenAI
- **Vector Store**: ChromaDB for fast local similarity search
- **Embeddings**: OpenAI text-embedding-3-small
- **LLM**: GPT-4o-mini for fast, accurate responses

## License

Prepared for the Rhode Island State Senate Committee demonstration.
