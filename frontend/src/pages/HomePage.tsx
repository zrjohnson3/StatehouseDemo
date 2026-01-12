import { Link } from 'react-router-dom'
import { motion } from 'framer-motion'
import { 
  FileSearch, 
  Brain, 
  Cog, 
  ArrowRight, 
  Sparkles,
  Building2,
  Shield,
  BookOpen
} from 'lucide-react'
import './HomePage.css'

const demos = [
  {
    id: 'rag',
    title: 'RAG Demo',
    subtitle: 'Retrieval-Augmented Generation',
    description: 'Ask questions about Rhode Island laws and legislation. See how AI finds relevant documents and generates accurate, cited answers.',
    icon: FileSearch,
    color: '#3b82f6',
    href: '/rag',
    features: ['Document Search', 'Source Citations', 'Grounded Answers'],
    ready: true,
  },
  {
    id: 'cot',
    title: 'Chain of Thought',
    subtitle: 'Step-by-Step Reasoning',
    description: 'Watch AI solve complex problems by breaking them into logical steps. See the potential for improved math and science education.',
    icon: Brain,
    color: '#8b5cf6',
    href: '/chain-of-thought',
    features: ['Visible Reasoning', 'Math Problems', 'Science Analysis'],
    ready: false,
  },
  {
    id: 'agentic',
    title: 'Agentic AI',
    subtitle: 'Autonomous Task Execution',
    description: 'See how AI agents can use tools to accomplish multi-step tasks. Explore applications for business automation and productivity.',
    icon: Cog,
    color: '#06b6d4',
    href: '/agentic',
    features: ['Tool Usage', 'Multi-Step Tasks', 'Business Workflows'],
    ready: false,
  },
]

export default function HomePage() {
  return (
    <div className="home-page">
      {/* Hero Section */}
      <section className="hero">
        <div className="hero-content">
          <motion.div 
            className="hero-badge"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
          >
            <Building2 size={16} />
            Rhode Island State Senate
          </motion.div>
          
          <motion.h1 
            className="hero-title"
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.1 }}
          >
            Understanding{' '}
            <span className="hero-highlight">Modern AI</span>
            <br />
            for Public Service
          </motion.h1>
          
          <motion.p 
            className="hero-description"
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.2 }}
          >
            Interactive demonstrations showcasing how artificial intelligence can enhance 
            government transparency, education, and productivity—with built-in safeguards 
            for accuracy and accountability.
          </motion.p>

          <motion.div 
            className="hero-stats"
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.3 }}
          >
            <div className="stat">
              <Shield className="stat-icon" />
              <div>
                <span className="stat-value">100%</span>
                <span className="stat-label">Source Cited</span>
              </div>
            </div>
            <div className="stat">
              <BookOpen className="stat-icon" />
              <div>
                <span className="stat-value">Transparent</span>
                <span className="stat-label">Reasoning</span>
              </div>
            </div>
            <div className="stat">
              <Sparkles className="stat-icon" />
              <div>
                <span className="stat-value">Live</span>
                <span className="stat-label">Demonstrations</span>
              </div>
            </div>
          </motion.div>
        </div>
      </section>

      {/* Demos Grid */}
      <section className="demos-section">
        <div className="demos-container">
          <motion.h2 
            className="section-title"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ duration: 0.5, delay: 0.4 }}
          >
            Explore the Demonstrations
          </motion.h2>
          
          <div className="demos-grid">
            {demos.map((demo, index) => (
              <motion.div
                key={demo.id}
                initial={{ opacity: 0, y: 40 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.5, delay: 0.5 + index * 0.1 }}
              >
                <Link 
                  to={demo.ready ? demo.href : '#'}
                  className={`demo-card ${!demo.ready ? 'demo-card-disabled' : ''}`}
                  style={{ '--accent-color': demo.color } as React.CSSProperties}
                >
                  <div className="demo-card-header">
                    <div 
                      className="demo-icon"
                      style={{ background: `${demo.color}20`, color: demo.color }}
                    >
                      <demo.icon size={28} />
                    </div>
                    {!demo.ready && (
                      <span className="coming-soon">Coming Soon</span>
                    )}
                  </div>
                  
                  <div className="demo-card-content">
                    <span className="demo-subtitle">{demo.subtitle}</span>
                    <h3 className="demo-title">{demo.title}</h3>
                    <p className="demo-description">{demo.description}</p>
                    
                    <div className="demo-features">
                      {demo.features.map((feature) => (
                        <span key={feature} className="demo-feature">
                          {feature}
                        </span>
                      ))}
                    </div>
                  </div>
                  
                  {demo.ready && (
                    <div className="demo-card-footer">
                      <span>Launch Demo</span>
                      <ArrowRight size={18} />
                    </div>
                  )}
                </Link>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="home-footer">
        <p>Prepared for the Rhode Island State Senate Committee</p>
        <p className="footer-date">January 2026</p>
      </footer>
    </div>
  )
}
