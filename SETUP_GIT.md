# Git Setup Guide - Rhode Island Statehouse AI Demo

## Current Status

✅ Git repository is initialized  
⚠️  No commits yet  
⚠️  Not connected to GitHub

---

## Step 1: Create Proper .gitignore

The `.gitignore` file has been created to exclude:
- Virtual environments (`venv/`, `.venv/`)
- Environment files (`.env`)
- Node modules (`node_modules/`)
- Vector database (`chroma_db/`)
- IDE files
- Logs and temporary files

**Note:** Sample documents in `backend/data/documents/` are ignored. You'll need to add your own documents separately.

---

## Step 2: Make Initial Commit

```bash
cd /Users/zachjohnson/Documents/Projects/StatehouseDemo

# Stage all files (respecting .gitignore)
git add .

# Make initial commit
git commit -m "Initial commit: RI Statehouse AI Demo

- RAG demo with FastAPI backend and React frontend
- Document ingestion and verification tools
- Presentation materials and documentation
- Sample RI legislative documents structure"
```

---

## Step 3: Create GitHub Repository

### Option A: Create on GitHub Website

1. Go to https://github.com/new
2. Repository name: `ri-statehouse-ai-demo` (or your choice)
3. Description: "AI demo for Rhode Island State Senate - RAG, Chain-of-Thought, and Agentic AI"
4. **Don't** initialize with README, .gitignore, or license (we already have these)
5. Click "Create repository"

### Option B: Use GitHub CLI (if installed)

```bash
gh repo create ri-statehouse-ai-demo \
  --public \
  --description "AI demo for Rhode Island State Senate" \
  --source=. \
  --remote=origin \
  --push
```

---

## Step 4: Connect Local Repo to GitHub

After creating the GitHub repo, connect it:

```bash
# Add remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/ri-statehouse-ai-demo.git

# Or if using SSH:
# git remote add origin git@github.com:YOUR_USERNAME/ri-statehouse-ai-demo.git

# Verify remote
git remote -v

# Push to GitHub
git branch -M main
git push -u origin main
```

---

## Step 5: Verify Setup

```bash
# Check status
git status

# View remotes
git remote -v

# View commit history
git log --oneline
```

---

## What Gets Committed

✅ **Included:**
- All source code (Python, TypeScript, React)
- Configuration files
- Documentation (README, guides, scripts)
- Project structure

❌ **Excluded (via .gitignore):**
- Virtual environments
- Node modules
- Environment variables (`.env`)
- Vector database files
- Logs and temporary files
- IDE-specific files

---

## Important: Environment Variables

**Never commit `.env` files!** They contain your OpenAI API key.

The `.env` file is already in `.gitignore`, but verify:

```bash
# Check if .env is ignored
git check-ignore backend/.env
# Should output: backend/.env
```

**For team members:** They'll need to:
1. Copy `backend/env.example` to `backend/.env`
2. Add their own API key

---

## Future Workflow

### Making Changes

```bash
# Check what changed
git status

# Stage changes
git add .

# Commit
git commit -m "Description of changes"

# Push to GitHub
git push
```

### Adding New Files

```bash
# Add specific file
git add path/to/file

# Or add all changes
git add .

# Commit and push
git commit -m "Add new feature"
git push
```

---

## Branching Strategy (Optional)

For a demo project, `main` branch is fine. But if you want to experiment:

```bash
# Create feature branch
git checkout -b feature/new-demo

# Make changes, commit
git add .
git commit -m "Add new demo feature"

# Push branch
git push -u origin feature/new-demo

# Merge back to main (on GitHub or locally)
git checkout main
git merge feature/new-demo
git push
```

---

## Troubleshooting

### "Repository not found" error

**Problem:** Remote URL is wrong or repo doesn't exist

**Fix:**
```bash
# Check remote
git remote -v

# Update remote URL
git remote set-url origin https://github.com/YOUR_USERNAME/ri-statehouse-ai-demo.git
```

### "Permission denied" error

**Problem:** Not authenticated with GitHub

**Fix:**
- Use HTTPS with personal access token, or
- Set up SSH keys: https://docs.github.com/en/authentication/connecting-to-github-with-ssh

### "Large files" error

**Problem:** Trying to commit large files (like PDFs)

**Fix:** Large documents should be in `.gitignore`. If needed:
```bash
# Remove from git (but keep locally)
git rm --cached backend/data/documents/large-file.pdf

# Add to .gitignore
echo "backend/data/documents/*.pdf" >> .gitignore
```

---

## Quick Setup Commands (Copy-Paste)

```bash
# 1. Make initial commit
cd /Users/zachjohnson/Documents/Projects/StatehouseDemo
git add .
git commit -m "Initial commit: RI Statehouse AI Demo"

# 2. Create repo on GitHub (do this manually on github.com)
#    Then add remote:
git remote add origin https://github.com/YOUR_USERNAME/ri-statehouse-ai-demo.git

# 3. Push to GitHub
git branch -M main
git push -u origin main
```

---

## Repository Structure (What Gets Committed)

```
StatehouseDemo/
├── .gitignore                    ✅
├── README.md                     ✅
├── QUICKSTART.md                 ✅
├── PRESENTATION_SCRIPT.md        ✅
├── backend/
│   ├── app/                      ✅
│   ├── requirements.txt          ✅
│   ├── env.example                ✅
│   └── data/
│       └── documents/
│           └── .gitkeep          ✅ (keeps directory, ignores content)
├── frontend/
│   ├── src/                      ✅
│   ├── package.json              ✅
│   └── vite.config.ts            ✅
└── scripts/                      ✅
```

---

## Next Steps

1. ✅ Review `.gitignore` (already created)
2. ✅ Make initial commit (commands above)
3. ⏳ Create GitHub repository
4. ⏳ Connect and push
5. ✅ Share repository URL with team

---

## Security Reminders

- ✅ `.env` is in `.gitignore` (API keys safe)
- ✅ `venv/` is ignored (don't commit dependencies)
- ✅ `chroma_db/` is ignored (vector database stays local)
- ⚠️  **Never commit API keys or secrets!**

---

## Helpful Git Commands

```bash
# View what's tracked
git ls-files

# View what's ignored
git status --ignored

# View changes
git diff

# View commit history
git log --oneline --graph

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Check if file is ignored
git check-ignore path/to/file
```
