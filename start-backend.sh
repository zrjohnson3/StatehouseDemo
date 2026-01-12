#!/bin/bash
# Start the Rhode Island Statehouse AI Demo Backend

cd "$(dirname "$0")/backend"

# Check if .env exists
if [ ! -f .env ]; then
    echo "❌ Error: .env file not found!"
    echo ""
    echo "Create a .env file with your OpenAI API key:"
    echo "  echo 'OPENAI_API_KEY=sk-your-key-here' > backend/.env"
    echo ""
    exit 1
fi

# Activate virtual environment
if [ ! -d venv ]; then
    echo "❌ Error: Virtual environment not found!"
    echo ""
    echo "Create it with: /opt/homebrew/bin/python3.11 -m venv backend/venv"
    exit 1
fi

source venv/bin/activate

echo "🚀 Starting RI Statehouse AI Demo Backend..."
echo "📡 Backend will run at http://localhost:8000"
echo ""

python -m uvicorn app.main:app --reload --port 8000
