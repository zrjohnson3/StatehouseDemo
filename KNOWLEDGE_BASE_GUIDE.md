# Knowledge Base Explorer Guide

## Quick Commands

### See What's in the Knowledge Base

```bash
cd backend
source venv/bin/activate

# Full exploration (recommended)
python explore-knowledge-base.py

# Simple list
python list-documents.py
```

---

## Understanding Your Knowledge Base

### 1. Document Overview

**Command:**
```bash
python explore-knowledge-base.py
```

**Shows:**
- Total number of documents
- Total number of chunks
- Document titles and filenames
- Average chunks per document

**Example Output:**
```
📚 DOCUMENTS IN KNOWLEDGE BASE
Total Documents: 3
Total Chunks: 23
Average Chunks per Document: 7.7

Document Details:
1. Ri Climate Resilience Act 2024
   Filename: ri_climate_resilience_act_2024.txt
   Chunks: ~8
```

### 2. Sample Chunks

**What it shows:**
- Preview of actual text chunks
- Which document each chunk comes from
- Page numbers (if available)

**Why it matters:**
- See how documents are split
- Verify content is correct
- Understand chunk boundaries

### 3. Topic Analysis

**What it shows:**
- Most common terms
- Section references
- Financial amounts
- Key topics

**Example:**
```
Most Common Terms:
  Section: 45
  Rhode Island: 32
  Municipal: 18
  Climate: 15
```

### 4. Search for Keywords

**Command:**
```bash
python explore-knowledge-base.py --search "LEED" "education" "budget"
```

**Shows:**
- Which chunks contain your keywords
- Which documents mention them
- Preview of relevant text

**Use cases:**
- Find all mentions of a topic
- Verify coverage of specific subjects
- Check if documents contain expected content

### 5. Test Queries

**Command:**
```bash
python explore-knowledge-base.py --query "What are the LEED requirements?"
```

**Shows:**
- Whether the system can answer
- What sources are used
- Answer preview

---

## Categories and Organization

### Current Document Categories

Based on sample documents:

1. **Climate & Environment**
   - Climate Resilience Act 2024
   - Topics: LEED standards, green bonds, flood resilience

2. **Housing**
   - Affordable Housing Act 2023
   - Topics: Tax credits, eligibility, first-time homebuyers

3. **Budget & Finance**
   - FY2025 Budget Summary
   - Topics: Education funding, healthcare, infrastructure

### Adding Categories

When you add documents, they'll be automatically categorized by:
- **Filename** - Used as document title
- **Content** - Analyzed for topics
- **Source** - Tracked in metadata

**Best practice:** Use descriptive filenames:
- `ri_education_bill_2024.pdf` ✅
- `document1.pdf` ❌

---

## Accuracy Verification

### Method 1: Automated Testing

```bash
python verify-documents.py
```

Tests:
- Index has data
- Sample questions return answers
- Keywords are found
- Sources are cited

### Method 2: Manual Verification

**Step 1: List documents**
```bash
python list-documents.py
```

**Step 2: Search for specific content**
```bash
python explore-knowledge-base.py --search "your keyword"
```

**Step 3: Test specific questions**
```bash
python explore-knowledge-base.py --query "your question"
```

**Step 4: Verify against source**
- Check the answer matches the source document
- Verify citations are correct
- Confirm numbers/facts are accurate

---

## Understanding Chunks

### What are Chunks?

Documents are split into smaller pieces (chunks) for:
- **Faster search** - Smaller pieces are easier to match
- **Better relevance** - Can find specific sections
- **Context management** - Fit within model limits

### Chunk Settings

**Current:**
- Size: 1000 characters
- Overlap: 200 characters

**Why overlap?**
- Prevents losing context at boundaries
- Ensures related information stays together

### Viewing Chunks

```bash
python explore-knowledge-base.py
```

Look at the "Sample Document Chunks" section to see:
- How documents are split
- What each chunk contains
- Where boundaries are

---

## Improving Knowledge Base Quality

### 1. Check Coverage

**Question:** Does the knowledge base cover your demo topics?

**Check:**
```bash
python explore-knowledge-base.py --search "your topic"
```

If no results, add relevant documents.

### 2. Verify Accuracy

**Question:** Are answers correct?

**Check:**
1. Ask a question
2. Get the answer
3. Open the source document
4. Verify the answer matches

### 3. Check Completeness

**Question:** Are documents complete?

**Check:**
- Documents should be full bills/acts, not summaries
- All relevant sections should be included
- No missing pages or corrupted text

### 4. Organize by Category

**Question:** Can you find documents by topic?

**Current organization:**
- By filename (automatic)
- By content (searchable)

**Future enhancement:** Add category tags to metadata

---

## Common Questions

### Q: How do I see all documents?

**A:**
```bash
python list-documents.py
```

### Q: How do I find what topics are covered?

**A:**
```bash
python explore-knowledge-base.py
```
Look at the "Topic Analysis" section.

### Q: How do I verify a specific fact?

**A:**
```bash
# Search for the fact
python explore-knowledge-base.py --search "specific fact"

# Or test a question
python explore-knowledge-base.py --query "question about the fact"
```

### Q: How do I know if documents are indexed correctly?

**A:**
```bash
# Check index status
python debug-index.py

# Verify accuracy
python verify-documents.py
```

### Q: How do I see what a specific document contains?

**A:**
```bash
# Search for content from that document
python explore-knowledge-base.py --search "keyword from document"

# Or look at sample chunks
python explore-knowledge-base.py
```

---

## Advanced Exploration

### Export Knowledge Base Summary

```bash
python explore-knowledge-base.py > knowledge-base-report.txt
```

### Search Multiple Keywords

```bash
python explore-knowledge-base.py --search "keyword1" "keyword2" "keyword3"
```

### Test Multiple Queries

Create a test file:
```bash
cat > test-queries.txt << EOF
What are LEED requirements?
How much for education?
What is affordable housing?
EOF
```

Then test each:
```bash
while read query; do
  echo "Testing: $query"
  python explore-knowledge-base.py --query "$query"
  echo "---"
done < test-queries.txt
```

---

## Next Steps

1. **Explore your knowledge base:**
   ```bash
   python explore-knowledge-base.py
   ```

2. **Verify accuracy:**
   ```bash
   python verify-documents.py
   ```

3. **Add more documents** (if needed):
   - Place in `backend/data/documents/`
   - Run `python debug-index.py`

4. **Test your demo questions:**
   ```bash
   python explore-knowledge-base.py --query "your demo question"
   ```

---

## Summary

**Quick Commands:**
- `python explore-knowledge-base.py` - Full exploration
- `python list-documents.py` - Simple list
- `python verify-documents.py` - Accuracy testing
- `python explore-knowledge-base.py --search "keyword"` - Search
- `python explore-knowledge-base.py --query "question"` - Test query

**Key Files:**
- `backend/explore-knowledge-base.py` - Main explorer
- `backend/list-documents.py` - Simple lister
- `backend/verify-documents.py` - Accuracy tester
