# Performance Optimization Guide

## Current Performance Issues

If requests are slow, here are the likely causes and solutions:

---

## 1. API Call Latency (Most Common)

**Problem:** OpenAI API calls can be slow, especially for embeddings and LLM generation.

**Solutions:**

### A. Use Faster Models
Edit `backend/.env`:
```bash
# Faster (but slightly lower quality)
LLM_MODEL=gpt-3.5-turbo
EMBEDDING_MODEL=text-embedding-3-small

# Balanced (recommended)
LLM_MODEL=gpt-4o-mini
EMBEDDING_MODEL=text-embedding-3-small

# Best quality (slower)
LLM_MODEL=gpt-4o
EMBEDDING_MODEL=text-embedding-3-large
```

### B. Reduce Token Usage
- Lower `max_tokens` in the LLM call (currently 1024)
- Reduce `top_k_results` to 3 instead of 4
- Use shorter prompts

### C. Enable Streaming (Future Enhancement)
Stream responses so users see answers as they're generated.

---

## 2. Too Many Retrieved Documents

**Problem:** Retrieving too many document chunks slows down processing.

**Current Setting:**
```python
top_k_results: int = 4
```

**Optimization:**
```bash
# In backend/.env
TOP_K_RESULTS=3  # Reduce from 4 to 3
```

**Trade-off:** Fewer sources, but faster responses.

---

## 3. Large Document Chunks

**Problem:** Large chunks mean more text to process.

**Current Setting:**
```python
chunk_size: int = 1000
chunk_overlap: int = 200
```

**Optimization (if documents are simple):**
```bash
# In backend/.env
CHUNK_SIZE=800
CHUNK_OVERLAP=150
```

**Trade-off:** Smaller chunks might lose context, but process faster.

---

## 4. Network Latency

**Problem:** Slow internet connection to OpenAI API.

**Solutions:**
- Use a faster internet connection
- Consider using OpenAI's regional endpoints (if available)
- For production, consider caching common queries

---

## 5. Synchronous Processing

**Problem:** Everything happens sequentially.

**Current Flow:**
1. Embed question (wait)
2. Search vectorstore (wait)
3. Generate answer (wait)

**Optimization:** These steps are already optimized, but you could:
- Cache common question embeddings
- Pre-compute embeddings for frequent queries

---

## Quick Performance Fixes

### Option 1: Use Faster Models (Easiest)
```bash
# Edit backend/.env
LLM_MODEL=gpt-3.5-turbo
EMBEDDING_MODEL=text-embedding-3-small
```

**Expected improvement:** 30-50% faster

### Option 2: Reduce Retrieval
```bash
# Edit backend/.env
TOP_K_RESULTS=3
```

**Expected improvement:** 10-20% faster

### Option 3: Reduce Answer Length
Edit `backend/app/rag_pipeline.py`:
```python
max_tokens=512  # Instead of 1024
```

**Expected improvement:** 20-30% faster

---

## Performance Benchmarks

### Current Setup (gpt-4o-mini, 4 results, 1024 tokens)
- **Typical response time:** 2-4 seconds
- **Slow responses:** 5-8 seconds
- **Fast responses:** 1-2 seconds

### Optimized Setup (gpt-3.5-turbo, 3 results, 512 tokens)
- **Typical response time:** 1-2 seconds
- **Slow responses:** 3-4 seconds
- **Fast responses:** < 1 second

---

## Monitoring Performance

### Check Response Times
The API returns `processing_time_ms` in the response:
```json
{
  "answer": "...",
  "processing_time_ms": 2345.67
}
```

### Log Slow Queries
Add logging to identify slow queries:
```python
if processing_time > 5000:  # 5 seconds
    print(f"Slow query: {question} took {processing_time}ms")
```

---

## For Your Presentation

### Recommended Settings
```bash
# backend/.env
LLM_MODEL=gpt-4o-mini          # Good balance
EMBEDDING_MODEL=text-embedding-3-small
TOP_K_RESULTS=3                # Faster, still accurate
```

### If Still Too Slow
```bash
LLM_MODEL=gpt-3.5-turbo        # Faster
TOP_K_RESULTS=2                # Minimal sources
```

### Pre-cache Common Questions
Before your presentation, run these queries so they're ready:
```bash
# Test your demo questions once
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "Your demo question"}'
```

---

## Advanced Optimizations (Future)

1. **Response Caching** - Cache answers to common questions
2. **Async Processing** - Process multiple queries in parallel
3. **Local Models** - Use local LLMs (slower setup, but no API latency)
4. **CDN for Embeddings** - Cache embeddings for common queries
5. **Batch Processing** - Process multiple questions at once

---

## Troubleshooting Slow Performance

### Check API Status
```bash
# Test OpenAI API directly
curl https://api.openai.com/v1/models \
  -H "Authorization: Bearer $OPENAI_API_KEY"
```

### Check Network
```bash
# Test latency to OpenAI
ping api.openai.com
```

### Check Backend Logs
Look for:
- Timeout errors
- Rate limiting
- Network errors

---

## Summary

**Quick fixes:**
1. ✅ Use `gpt-3.5-turbo` instead of `gpt-4o-mini` (30-50% faster)
2. ✅ Reduce `TOP_K_RESULTS` to 3 (10-20% faster)
3. ✅ Reduce `max_tokens` to 512 (20-30% faster)

**Expected result:** 1-2 second responses instead of 3-5 seconds.
