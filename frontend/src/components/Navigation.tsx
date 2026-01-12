import { Link, useLocation } from 'react-router-dom'
import { FileSearch, Brain, Cog, Home, Anchor } from 'lucide-react'
import './Navigation.css'

const navItems = [
  { href: '/', label: 'Home', icon: Home },
  { href: '/rag', label: 'RAG Demo', icon: FileSearch },
  { href: '/chain-of-thought', label: 'Chain of Thought', icon: Brain },
  { href: '/agentic', label: 'Agentic AI', icon: Cog },
]

export default function Navigation() {
  const location = useLocation()

  return (
    <nav className="nav">
      <div className="nav-container">
        <Link to="/" className="logo">
          <Anchor className="logo-icon" />
          <div className="logo-text">
            <span className="logo-title">RI AI Demo</span>
            <span className="logo-subtitle">Statehouse</span>
          </div>
        </Link>

        <div className="nav-links">
          {navItems.map((item) => {
            const isActive = location.pathname === item.href
            return (
              <Link
                key={item.href}
                to={item.href}
                className={`nav-link ${isActive ? 'nav-link-active' : ''}`}
              >
                <item.icon size={18} />
                <span>{item.label}</span>
              </Link>
            )
          })}
        </div>

        <div className="nav-badge">
          <span className="status-dot" />
          Live Demo
        </div>
      </div>
    </nav>
  )
}
