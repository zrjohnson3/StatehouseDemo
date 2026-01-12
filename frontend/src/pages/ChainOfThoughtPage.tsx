import { Brain, Calculator, FlaskConical, Lightbulb } from 'lucide-react'
import './PlaceholderPage.css'

export default function ChainOfThoughtPage() {
  return (
    <div className="placeholder-page">
      <div className="placeholder-content">
        <div className="placeholder-icon-wrapper" style={{ '--accent': '#8b5cf6' } as React.CSSProperties}>
          <Brain size={48} />
        </div>
        <h1>Chain of Thought Prompting</h1>
        <p className="placeholder-subtitle">Step-by-Step AI Reasoning</p>
        
        <div className="placeholder-description">
          <p>
            This demo will showcase how AI can "show its work" when solving 
            complex problems—breaking down reasoning into visible, logical steps.
          </p>
          <p>
            Chain-of-thought prompting has shown remarkable improvements in AI 
            performance on math, science, and logical reasoning tasks.
          </p>
        </div>

        <div className="placeholder-features">
          <div className="placeholder-feature">
            <Calculator size={24} />
            <div>
              <h3>Math Problems</h3>
              <p>Watch AI solve word problems step by step</p>
            </div>
          </div>
          <div className="placeholder-feature">
            <FlaskConical size={24} />
            <div>
              <h3>Scientific Analysis</h3>
              <p>See logical deduction in action</p>
            </div>
          </div>
          <div className="placeholder-feature">
            <Lightbulb size={24} />
            <div>
              <h3>Visible Reasoning</h3>
              <p>Understand how AI reaches conclusions</p>
            </div>
          </div>
        </div>

        <div className="placeholder-coming-soon" style={{ '--accent': '#8b5cf6' } as React.CSSProperties}>
          <span className="placeholder-badge">Coming Soon</span>
          <p>This demo is under active development</p>
        </div>
      </div>
    </div>
  )
}
