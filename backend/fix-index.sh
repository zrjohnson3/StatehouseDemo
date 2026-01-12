#!/bin/bash
# Fix the index by re-ingesting documents and ensuring metadata is preserved

cd "$(dirname "$0")"

echo "🔧 Fixing Index and Metadata..."
echo ""

# Make sure we're using the correct virtual environment
if [ -d "venv" ]; then
    source venv/bin/activate
    echo "✓ Using venv virtual environment"
elif [ -d "../.venv" ]; then
    source ../.venv/bin/activate
    echo "✓ Using .venv virtual environment"
else
    echo "❌ No virtual environment found!"
    echo "   Run: /opt/homebrew/bin/python3.11 -m venv venv"
    exit 1
fi

# Check if packages are installed
python -c "import langchain_openai" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "❌ Missing packages! Installing..."
    pip install -r requirements.txt
fi

# Delete old index to force re-ingestion
if [ -d "data/chroma_db" ]; then
    echo "🗑️  Removing old index..."
    rm -rf data/chroma_db
fi

# Re-ingest documents
echo "📚 Re-ingesting documents..."
python debug-index.py

echo ""
echo "✅ Done! Index should now have proper metadata."
echo ""
echo "Verify with: python verify-documents.py"
