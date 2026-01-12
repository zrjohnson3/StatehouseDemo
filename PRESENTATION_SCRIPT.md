# Rhode Island Statehouse AI Demo - Presentation Script

**Audience:** Rhode Island State Senate Committee  
**Duration:** 5-10 minutes per section (RAG, Chain-of-Thought, Agentic AI)  
**Goal:** Demonstrate AI capabilities with transparency and accountability

---

## Opening: Setting the Context

> "Good morning/afternoon. Thank you for the opportunity to demonstrate how modern artificial intelligence can serve Rhode Island's legislative process with transparency, accuracy, and accountability.
>
> Today, I'll show you three AI technologies that have significant potential for government use:
> 1. **RAG** - Retrieval-Augmented Generation, which grounds AI answers in actual documents
> 2. **Chain-of-Thought** - AI reasoning that shows its work step-by-step
> 3. **Agentic AI** - AI systems that can use tools to complete complex tasks
>
> Let's start with RAG, which directly addresses one of the biggest concerns about AI: accuracy and trustworthiness."

---

## Part 1: RAG Demo Presentation (5-10 minutes)

### Introduction to RAG

> "The first technology I'll demonstrate is called **RAG**, which stands for Retrieval-Augmented Generation. This is specifically designed to solve a critical problem with AI: **hallucinations** - when AI makes up information that sounds plausible but is completely false.
>
> Traditional AI models are trained on internet data up to a certain date, and they can confidently state things that aren't true. For government use, this is unacceptable. We need AI that can only answer based on actual, verifiable documents."

### How RAG Works - The Pipeline

> "Let me show you exactly how RAG works. You'll see a visualization of the process as I demonstrate."

**[Show the pipeline visualization on screen]**

> "When you ask a question, here's what happens:

**Step 1: Question Input**
> "You type a natural language question, just like you would ask a colleague. For example: 'What are the LEED requirements for new municipal buildings?'"

**Step 2: Embedding**
> "The system converts your question into what's called an 'embedding' - a mathematical representation that captures the meaning of your question. Think of it like translating your question into a language that computers can understand semantically, not just word-for-word."

**Step 3: Vector Search**
> "This embedding is then compared against embeddings of every document chunk in our knowledge base. The system finds the most relevant passages - the ones that are semantically similar to your question. This happens in milliseconds."

**Step 4: Context Assembly**
> "The top matching document passages are retrieved and assembled. These are actual excerpts from Rhode Island legislative documents - real text from bills, acts, and reports."

**Step 5: LLM Generation**
> "The language model - in this case, GPT-4o-mini - receives your question along with ONLY these retrieved document excerpts. It's instructed to answer using ONLY this information, and to cite its sources."

**Step 6: Citation**
> "The answer is returned with explicit citations - you can see exactly which document, which section, and even the exact text that was used to generate the answer."

### Live Demonstration

> "Let me show you this in action. I'll ask a question about Rhode Island legislation."

**[Ask a demo question, e.g., "What are the LEED requirements for new municipal buildings?"]**

> "Notice two things:
> 1. **The answer appears** - grounded in actual legislation
> 2. **The sources are shown** - you can see the exact document text that was used
>
> This transparency is crucial. Every answer can be verified. If you don't trust the AI's interpretation, you can read the source document yourself."

### Why RAG Matters for Government

> "RAG solves three critical problems for government AI use:

**1. Accuracy**
> "Every answer is grounded in actual documents. The AI cannot make up information that isn't in your knowledge base."

**2. Transparency**
> "Every answer comes with citations. You can verify the source material yourself."

**3. Accountability**
> "If an answer is wrong, you can trace it back to the source document. This creates accountability that traditional AI lacks."

### Configuration and Setup

> "Now, let me explain how this system is configured and what's required to make it work accurately:

**Document Ingestion:**
> "The knowledge base consists of actual Rhode Island legislative documents - bills, acts, budget summaries. These are processed and indexed into what's called a 'vector database' - think of it as a searchable library of document chunks.
>
> For this demo, I've included:
> - The Climate Resilience Act of 2024
> - The Affordable Housing Act of 2023
> - The FY2025 Budget Summary
>
> In a production system, you would index all relevant legislation, making it searchable in seconds."

**Model Selection:**
> "The system uses two AI models:
> 1. **Embedding model** - Converts text to searchable vectors (text-embedding-3-small)
> 2. **Language model** - Generates answers (GPT-4o-mini)
>
> These can be configured based on your needs - faster models for speed, more powerful models for complex reasoning."

**Chunking Strategy:**
> "Documents are split into manageable chunks - typically 1000 characters with 200 characters of overlap. This ensures that:
> - Relevant information can be found even if it spans multiple sections
> - Context is preserved
> - The system can handle documents of any size"

### Potential Issues and Mitigations

> "Let me be transparent about potential issues and how we address them:

**Issue 1: Empty or Incomplete Knowledge Base**
> "If documents aren't properly indexed, the system will correctly say 'I don't have that information' rather than making something up. This is by design - it's better to admit ignorance than to hallucinate.
>
> **Mitigation:** We have verification tools to check the index status and re-ingest documents if needed."

**Issue 2: Outdated Information**
> "The system only knows what's in the indexed documents. If a bill is updated, you need to re-index it.
>
> **Mitigation:** The system can be updated by adding new documents and re-indexing. This takes minutes, not hours."

**Issue 3: Ambiguous Questions**
> "Some questions might match multiple documents with conflicting information.
>
> **Mitigation:** The system retrieves multiple sources and synthesizes them, showing you all relevant documents so you can see the full context."

**Issue 4: Model Limitations**
> "Even with RAG, the language model can misinterpret complex legal language.
>
> **Mitigation:** That's why source citations are critical - you can always verify the original text. The AI is a tool to help find information, not a replacement for human judgment."

### Real-World Applications

> "RAG systems like this could be used for:

**1. Constituent Services**
> "Citizens could ask questions about laws and get accurate, cited answers 24/7."

**2. Legislative Research**
> "Staff could quickly find relevant sections across hundreds of bills and acts."

**3. Policy Analysis**
> "Compare how different bills address the same issue, with full source citations."

**4. Public Transparency**
> "Make legislative information more accessible while maintaining accuracy and verifiability."

### Closing for RAG Section

> "RAG demonstrates that AI can be both powerful and trustworthy when properly designed. The key is transparency - every answer is traceable to its source.
>
> Questions?"

---

## Part 2: Chain-of-Thought Prompting (5-10 minutes)

### Introduction

> "The second technology I'll demonstrate is **Chain-of-Thought Prompting**. This addresses another critical concern: can we trust AI's reasoning process?
>
> Traditional AI gives you an answer, but you don't know how it got there. Chain-of-Thought makes the reasoning visible, step-by-step."

### Why This Matters for Education

> "This has particular relevance for education, especially in math and science. Students need to see the problem-solving process, not just the answer. AI with Chain-of-Thought can:
> - Show its work, just like we teach students to do
> - Break down complex problems into logical steps
> - Help identify where reasoning might go wrong"

### How It Works

> "Instead of jumping straight to an answer, the AI is prompted to:
> 1. Understand the problem
> 2. Break it into steps
> 3. Solve each step
> 4. Verify the solution
>
> This makes the reasoning process transparent and educational."

**[Demonstrate with a math or science problem]**

### Potential in Education

> "Imagine a student struggling with a word problem. Instead of just giving the answer, an AI tutor could:
> - Show each step of the solution
> - Explain the reasoning
> - Help identify where the student's thinking went wrong
>
> This could be transformative for personalized learning, especially in subjects where showing your work is essential."

### Limitations and Considerations

> "However, we must be careful:
> - The reasoning might still contain errors
> - Students need to learn to think, not just follow AI steps
> - This is a tool to support learning, not replace it"

---

## Part 3: Agentic AI (5-10 minutes)

### Introduction

> "The third technology is **Agentic AI** - AI systems that can use tools and take actions to complete multi-step tasks autonomously."

### How It Works

> "Unlike simple chatbots, agentic AI can:
> - Use external tools (databases, APIs, software)
> - Break complex tasks into steps
> - Make decisions about what to do next
> - Verify its work before completing"

### Business Applications

> "For government operations, this could:
> - Automate routine data entry and processing
> - Coordinate information across multiple systems
> - Handle multi-step workflows with human oversight
> - Reduce administrative burden on staff"

### Safety and Control

> "Critical for government use:
> - **Human oversight** - All actions require approval
> - **Audit trails** - Every action is logged
> - **Limited scope** - Agents only do what they're authorized to do
> - **Reversibility** - Actions can be undone if needed"

---

## Closing: The Big Picture

> "These three technologies - RAG, Chain-of-Thought, and Agentic AI - represent different aspects of making AI trustworthy and useful for government:
>
> - **RAG** ensures accuracy through source grounding
> - **Chain-of-Thought** ensures transparency through visible reasoning
> - **Agentic AI** ensures control through oversight and limits
>
> Together, they show that AI can be a powerful tool for government when designed with accountability, transparency, and human oversight as core principles.
>
> The future of AI in government isn't about replacing human judgment - it's about augmenting it with tools that are accurate, transparent, and controllable.
>
> Thank you. I'm happy to answer any questions or provide more technical details."

---

## Q&A Preparation

### Anticipated Questions

**Q: "How do we know the AI won't make mistakes?"**
> A: "We don't guarantee it won't make mistakes - no system is perfect. But RAG ensures that:
> - Every answer is traceable to a source document
> - You can verify the source yourself
> - The system admits when it doesn't know something
> This is about reducing errors and making them detectable, not eliminating them entirely."

**Q: "What about privacy and security?"**
> A: "The documents are stored locally. The only external calls are to OpenAI's API for embeddings and answer generation. No document content is stored by OpenAI - only the embeddings (mathematical representations). For sensitive documents, you could use a local model instead."

**Q: "How much does this cost?"**
> A: "For this demo, using GPT-4o-mini and text-embedding-3-small:
> - Embedding documents: ~$0.10 per 1,000 pages
> - Answering questions: ~$0.01-0.05 per question
> For a production system, costs scale with usage but remain relatively low."

**Q: "Can this work with our existing systems?"**
> A: "Yes. The backend is a standard REST API that can integrate with existing systems. Documents can be automatically ingested from your document management systems."

**Q: "What if a document is updated?"**
> A: "You re-index the updated document. The system can handle versioning, and the process takes minutes, not hours."

---

## Technical Details (If Asked)

### System Architecture
- **Frontend:** React + Vite (modern web interface)
- **Backend:** FastAPI (Python web framework)
- **Vector Store:** ChromaDB (local, no external database needed)
- **AI Models:** OpenAI (embeddings and language model)

### Performance
- **Indexing:** ~1-2 seconds per document page
- **Query time:** 1-3 seconds for answer generation
- **Accuracy:** Depends on document quality and model selection

### Scalability
- Can handle thousands of documents
- Query performance remains fast with proper indexing
- Can be deployed on-premises or in cloud

---

## Key Talking Points Summary

1. ✅ **Transparency** - Every answer is cited
2. ✅ **Accuracy** - Grounded in actual documents
3. ✅ **Accountability** - Traceable to sources
4. ✅ **Control** - Human oversight built-in
5. ✅ **Practical** - Real applications for government
6. ✅ **Honest** - Acknowledges limitations

---

## Presentation Tips

1. **Start with the problem** - Why do we need this?
2. **Show, don't just tell** - Live demos are powerful
3. **Be transparent** - Acknowledge limitations
4. **Emphasize control** - Humans remain in charge
5. **Connect to real use cases** - Constituent services, research, etc.
6. **End with questions** - Invite discussion

---

## Backup Plans

**If demo fails:**
- Have screenshots/videos ready
- Explain the concept even without live demo
- Offer to schedule a follow-up

**If questions are too technical:**
- "That's a great technical question - I can provide detailed documentation after the presentation"
- Focus on outcomes, not implementation details

**If concerns about AI:**
- Acknowledge valid concerns
- Emphasize transparency and control
- Position as a tool, not a replacement
