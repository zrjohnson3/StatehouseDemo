import { Cog, Mail, Calendar, Database, Workflow } from 'lucide-react'
import './PlaceholderPage.css'

export default function AgenticPage() {
  return (
    <div className="placeholder-page">
      <div className="placeholder-content">
        <div className="placeholder-icon-wrapper" style={{ '--accent': '#06b6d4' } as React.CSSProperties}>
          <Cog size={48} />
        </div>
        <h1>Agentic AI</h1>
        <p className="placeholder-subtitle">Autonomous Task Execution</p>
        
        <div className="placeholder-description">
          <p>
            This demo will showcase AI agents that can use tools and take actions 
            to accomplish multi-step tasks autonomously.
          </p>
          <p>
            See how AI can integrate with business systems to handle complex 
            workflows while maintaining human oversight and control.
          </p>
        </div>

        <div className="placeholder-features">
          <div className="placeholder-feature">
            <Mail size={24} />
            <div>
              <h3>Email & Communication</h3>
              <p>Draft, summarize, and organize correspondence</p>
            </div>
          </div>
          <div className="placeholder-feature">
            <Calendar size={24} />
            <div>
              <h3>Scheduling</h3>
              <p>Coordinate meetings and manage calendars</p>
            </div>
          </div>
          <div className="placeholder-feature">
            <Database size={24} />
            <div>
              <h3>Data Integration</h3>
              <p>Query and analyze information across systems</p>
            </div>
          </div>
          <div className="placeholder-feature">
            <Workflow size={24} />
            <div>
              <h3>Multi-Step Workflows</h3>
              <p>Execute complex processes with approval gates</p>
            </div>
          </div>
        </div>

        <div className="placeholder-coming-soon" style={{ '--accent': '#06b6d4' } as React.CSSProperties}>
          <span className="placeholder-badge">Coming Soon</span>
          <p>This demo is under active development</p>
        </div>
      </div>
    </div>
  )
}
