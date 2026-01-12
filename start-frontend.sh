#!/bin/bash
# Start the Rhode Island Statehouse AI Demo Frontend

cd "$(dirname "$0")/frontend"

echo "🚀 Starting RI Statehouse AI Demo Frontend..."
echo "🌐 Frontend will run at http://localhost:5173"
echo ""

yarn dev
