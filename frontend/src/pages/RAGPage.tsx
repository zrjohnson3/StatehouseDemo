import { useState, useRef, useEffect } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import {
  Send,
  FileText,
  Search,
  Cpu,
  CheckCircle,
  Hash,
  MessageCircle,
  Loader2,
  ChevronRight,
  BookOpen,
  Sparkles,
  AlertCircle,
  Clock
} from 'lucide-react'
import './RAGPage.css'

interface Source {
  title: string
  page: number | null
  snippet: string
  relevance_score: number | null
}

interface QueryResponse {
  answer: string
  sources: Source[]
  processing_time_ms: number
}

const pipelineSteps = [
  { id: 1, name: 'Question', icon: MessageCircle, description: 'Your natural language query' },
  { id: 2, name: 'Embedding', icon: Hash, description: 'Converting to semantic vector' },
  { id: 3, name: 'Search', icon: Search, description: 'Finding relevant documents' },
  { id: 4, name: 'Context', icon: FileText, description: 'Assembling source material' },
  { id: 5, name: 'Generate', icon: Cpu, description: 'AI creates grounded answer' },
  { id: 6, name: 'Cite', icon: CheckCircle, description: 'Attaching source references' },
]

const exampleQuestions = [
  "What are the LEED requirements for new municipal buildings in Rhode Island?",
  "How much did the FY2025 budget allocate to K-12 education?",
  "What are the eligibility requirements for the Rhode Island Housing Tax Credit?",
  "What is the Climate Resilience Fund and how is it funded?",
]

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export default function RAGPage() {
  const [question, setQuestion] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [response, setResponse] = useState<QueryResponse | null>(null)
  const [error, setError] = useState<string | null>(null)
  const [activeStep, setActiveStep] = useState(0)
  const [showPipeline, setShowPipeline] = useState(true)
  const inputRef = useRef<HTMLInputElement>(null)

  // Simulate pipeline progress during loading
  useEffect(() => {
    if (isLoading) {
      const interval = setInterval(() => {
        setActiveStep((prev) => (prev < 6 ? prev + 1 : prev))
      }, 400)
      return () => clearInterval(interval)
    } else {
      setActiveStep(0)
    }
  }, [isLoading])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!question.trim() || isLoading) return

    setIsLoading(true)
    setError(null)
    setResponse(null)
    setActiveStep(1)

    try {
      const res = await fetch(`${API_URL}/ask`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ question: question.trim() }),
      })

      if (!res.ok) {
        throw new Error(`Server error: ${res.status}`)
      }

      const data: QueryResponse = await res.json()
      setResponse(data)
      setActiveStep(6)
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : 'Failed to connect to the server. Make sure the backend is running.'
      )
    } finally {
      setIsLoading(false)
    }
  }

  const handleExampleClick = (example: string) => {
    setQuestion(example)
    inputRef.current?.focus()
  }

  return (
    <div className="rag-page">
      {/* Header */}
      <header className="rag-header">
        <div className="rag-header-content">
          <div className="rag-header-badge">
            <BookOpen size={16} />
            Retrieval-Augmented Generation
          </div>
          <h1 className="rag-header-title">
            Ask Rhode Island's Legislative Documents
          </h1>
          <p className="rag-header-description">
            See how AI retrieves relevant information from actual Rhode Island laws and 
            generates accurate answers with source citations. No hallucinations—every 
            answer is grounded in real documents.
          </p>
        </div>
      </header>

      {/* Pipeline Visualization */}
      <AnimatePresence>
        {showPipeline && (
          <motion.section 
            className="pipeline-section"
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: 'auto' }}
            exit={{ opacity: 0, height: 0 }}
          >
            <div className="pipeline-header">
              <h2>How RAG Works</h2>
              <button 
                className="toggle-btn"
                onClick={() => setShowPipeline(false)}
              >
                Hide
              </button>
            </div>
            <div className="pipeline">
              {pipelineSteps.map((step, index) => (
                <div
                  key={step.id}
                  className={`pipeline-step ${
                    activeStep >= step.id ? 'pipeline-step-active' : ''
                  } ${activeStep === step.id ? 'pipeline-step-current' : ''}`}
                >
                  <div className="step-icon">
                    <step.icon size={20} />
                  </div>
                  <span className="step-name">{step.name}</span>
                  <span className="step-desc">{step.description}</span>
                  {index < pipelineSteps.length - 1 && (
                    <ChevronRight className="step-arrow" size={16} />
                  )}
                </div>
              ))}
            </div>
          </motion.section>
        )}
      </AnimatePresence>

      {!showPipeline && (
        <button 
          className="show-pipeline-btn"
          onClick={() => setShowPipeline(true)}
        >
          Show How RAG Works
        </button>
      )}

      {/* Main Content */}
      <div className="rag-main-content">
        {/* Query Section */}
        <section className="query-section">
          <form onSubmit={handleSubmit} className="query-form">
            <div className="input-wrapper">
              <Search className="input-icon" size={20} />
              <input
                ref={inputRef}
                type="text"
                value={question}
                onChange={(e) => setQuestion(e.target.value)}
                placeholder="Ask a question about Rhode Island legislation..."
                className="query-input"
                disabled={isLoading}
              />
              <button
                type="submit"
                disabled={!question.trim() || isLoading}
                className="submit-btn"
              >
                {isLoading ? (
                  <Loader2 className="spinner" size={20} />
                ) : (
                  <Send size={20} />
                )}
              </button>
            </div>
          </form>

          {/* Example Questions */}
          <div className="examples">
            <span className="examples-label">Try asking:</span>
            <div className="examples-list">
              {exampleQuestions.map((example, i) => (
                <button
                  key={i}
                  className="example-btn"
                  onClick={() => handleExampleClick(example)}
                >
                  {example}
                </button>
              ))}
            </div>
          </div>
        </section>

        {/* Results Section */}
        <AnimatePresence mode="wait">
          {error && (
            <motion.div
              className="error-card"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20 }}
            >
              <AlertCircle size={24} />
              <div>
                <h3>Connection Error</h3>
                <p>{error}</p>
                <p className="error-hint">
                  Make sure the backend server is running on {API_URL}
                </p>
              </div>
            </motion.div>
          )}

          {isLoading && (
            <motion.div
              className="loading-card"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20 }}
            >
              <Sparkles className="loading-icon" size={32} />
              <p>Searching documents and generating answer...</p>
            </motion.div>
          )}

          {response && !isLoading && (
            <motion.div
              className="results-container"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20 }}
            >
              {/* Answer Panel */}
              <div className="answer-panel">
                <div className="panel-header answer-header">
                  <Sparkles size={20} />
                  <h2>AI Answer</h2>
                  <div className="processing-time">
                    <Clock size={14} />
                    {response.processing_time_ms.toFixed(0)}ms
                  </div>
                </div>
                <div className="answer-content">
                  <p>{response.answer}</p>
                </div>
                <div className="answer-footer">
                  <span className="sources-count">
                    <FileText size={16} />
                    {response.sources.length} source{response.sources.length !== 1 ? 's' : ''} cited
                  </span>
                </div>
              </div>

              {/* Sources Panel */}
              <div className="sources-panel">
                <div className="panel-header sources-header">
                  <BookOpen size={20} />
                  <h2>Source Documents</h2>
                </div>
                <div className="sources-list">
                  {response.sources.map((source, index) => (
                    <motion.div
                      key={index}
                      className="source-card"
                      initial={{ opacity: 0, x: 20 }}
                      animate={{ opacity: 1, x: 0 }}
                      transition={{ delay: index * 0.1 }}
                    >
                      <div className="source-header">
                        <span className="source-number">{index + 1}</span>
                        <div className="source-title">
                          <h4>{source.title}</h4>
                          {source.page && (
                            <span className="source-page">Page {source.page}</span>
                          )}
                        </div>
                        {source.relevance_score && (
                          <span className="relevance-score">
                            {(source.relevance_score * 100).toFixed(0)}% match
                          </span>
                        )}
                      </div>
                      <p className="source-snippet">{source.snippet}</p>
                    </motion.div>
                  ))}
                </div>
              </div>
            </motion.div>
          )}
        </AnimatePresence>
      </div>

      {/* Educational Footer */}
      <footer className="rag-footer">
        <div className="rag-footer-content">
          <div className="footer-section">
            <h3>Why RAG Matters</h3>
            <p>
              Traditional AI models can "hallucinate" - generating plausible-sounding 
              but incorrect information. RAG solves this by grounding every answer in 
              actual source documents, ensuring accuracy and accountability.
            </p>
          </div>
          <div className="footer-section">
            <h3>For Government Use</h3>
            <p>
              RAG systems can help constituents quickly find information in complex 
              legislation, assist staff in researching policy, and ensure that AI-generated 
              responses about laws are always verifiable.
            </p>
          </div>
        </div>
      </footer>
    </div>
  )
}
