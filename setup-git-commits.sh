#!/bin/bash
# Organize git commits in logical progression
# This script creates a clean commit history showing the project's development

cd "$(dirname "$0")"

echo "🚀 Organizing Git Commits - RI Statehouse AI Demo"
echo "=================================================="
echo ""
echo "This will create organized commits showing the project progression."
echo ""

# Check if git is initialized
if [ ! -d .git ]; then
    echo "❌ Git not initialized. Run: git init"
    exit 1
fi

# Check if there are uncommitted changes
if [ -z "$(git status --porcelain)" ]; then
    echo "✅ No changes to commit. Repository is clean."
    exit 0
fi

echo "📝 Creating organized commits..."
echo ""

# Commit 1: Project foundation and structure
echo "1️⃣  Committing project foundation..."
git add README.md .gitignore
git commit -m "docs: Add project README and gitignore

- Initial project documentation
- Git ignore configuration for Python, Node, and sensitive files"

# Commit 2: Backend foundation
echo "2️⃣  Committing backend foundation..."
git add backend/requirements.txt backend/app/__init__.py backend/app/config.py backend/app/models.py
git commit -m "feat(backend): Set up FastAPI backend foundation

- Add Python dependencies (FastAPI, LangChain, ChromaDB)
- Configure settings management with Pydantic
- Define API request/response models"

# Commit 3: RAG pipeline core
echo "3️⃣  Committing RAG pipeline..."
git add backend/app/rag_pipeline.py
git commit -m "feat(backend): Implement RAG pipeline

- Document ingestion with PDF and text support
- Vector store integration with ChromaDB
- Query processing with OpenAI embeddings and LLM
- Source citation and metadata management"

# Commit 4: Backend API
echo "4️⃣  Committing backend API..."
git add backend/app/main.py
git commit -m "feat(backend): Create FastAPI application

- REST API endpoints for queries and document management
- CORS configuration for frontend
- Health check and index status endpoints
- Auto-ingestion on startup"

# Commit 5: Sample documents structure
echo "5️⃣  Committing sample documents structure..."
git add backend/data/documents/.gitkeep backend/env.example
git commit -m "docs(backend): Add document structure and env template

- Document directory structure
- Environment variable template
- Sample document placeholders"

# Commit 6: Backend utilities
echo "6️⃣  Committing backend utilities..."
git add backend/debug-index.py backend/verify-documents.py backend/explore-knowledge-base.py backend/list-documents.py backend/fix-index.sh
git commit -m "feat(backend): Add development and verification tools

- Index debugging and re-ingestion script
- Document verification and accuracy testing
- Knowledge base exploration tools
- Index repair utilities"

# Commit 7: Frontend foundation
echo "7️⃣  Committing frontend foundation..."
git add frontend/package.json frontend/tsconfig.json frontend/tsconfig.app.json frontend/tsconfig.node.json frontend/vite.config.ts frontend/index.html frontend/.gitignore frontend/README.md frontend/eslint.config.js frontend/yarn.lock
git commit -m "feat(frontend): Set up React + Vite frontend

- TypeScript configuration
- Vite build setup
- ESLint configuration
- Project dependencies (React, Router, Framer Motion)
- Yarn lockfile"

# Commit 8: Frontend core components
echo "8️⃣  Committing frontend core..."
git add frontend/src/main.tsx frontend/src/App.tsx frontend/src/index.css frontend/src/App.css frontend/src/assets/ frontend/public/
git commit -m "feat(frontend): Create core application structure

- React Router setup
- Global styles and theme
- Main application component
- Public assets and icons"

# Commit 9: Navigation
echo "9️⃣  Committing navigation..."
git add frontend/src/components/
git commit -m "feat(frontend): Add navigation component

- Top navigation bar with routing
- Active state management
- Responsive design"

# Commit 10: Home page
echo "🔟 Committing home page..."
git add frontend/src/pages/HomePage.tsx frontend/src/pages/HomePage.css
git commit -m "feat(frontend): Create home page with demo overview

- Hero section with project introduction
- Demo cards for RAG, Chain-of-Thought, and Agentic AI
- Responsive layout and animations"

# Commit 11: RAG demo page
echo "1️⃣1️⃣  Committing RAG demo page..."
git add frontend/src/pages/RAGPage.tsx frontend/src/pages/RAGPage.css
git commit -m "feat(frontend): Implement RAG demo interface

- Interactive query interface
- Pipeline visualization
- Answer and source citation display
- Example questions and error handling"

# Commit 12: Placeholder pages
echo "1️⃣2️⃣  Committing placeholder pages..."
git add frontend/src/pages/ChainOfThoughtPage.tsx frontend/src/pages/AgenticPage.tsx frontend/src/pages/PlaceholderPage.css
git commit -m "feat(frontend): Add Chain-of-Thought and Agentic AI pages

- Placeholder pages for future demos
- Feature previews and coming soon indicators"

# Commit 13: Documentation
echo "1️⃣3️⃣  Committing documentation..."
git add *.md
git commit -m "docs: Add comprehensive documentation

- Quick start guide
- Troubleshooting guide
- Document ingestion guide
- Presentation script
- Performance optimization guide
- Knowledge base exploration guide
- Git setup instructions"

# Commit 14: Scripts and utilities
echo "1️⃣4️⃣  Committing utility scripts..."
git add start-backend.sh start-frontend.sh setup-git-commits.sh
git commit -m "chore: Add convenience startup scripts

- Backend startup script
- Frontend startup script
- Git commit organization script"

echo ""
echo "✅ All commits created successfully!"
echo ""
echo "📊 Commit Summary:"
git log --oneline --graph -14
echo ""
echo "Next steps:"
echo "1. Review commits: git log --oneline"
echo "2. Create GitHub repository"
echo "3. Connect remote: git remote add origin <url>"
echo "4. Push: git push -u origin main"
echo ""
