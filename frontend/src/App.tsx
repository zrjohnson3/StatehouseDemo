import { Routes, Route } from 'react-router-dom'
import Navigation from './components/Navigation'
import HomePage from './pages/HomePage'
import RAGPage from './pages/RAGPage'
import ChainOfThoughtPage from './pages/ChainOfThoughtPage'
import AgenticPage from './pages/AgenticPage'
import './App.css'

function App() {
  return (
    <div className="app">
      <Navigation />
      <main className="main-content">
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/rag" element={<RAGPage />} />
          <Route path="/chain-of-thought" element={<ChainOfThoughtPage />} />
          <Route path="/agentic" element={<AgenticPage />} />
        </Routes>
      </main>
    </div>
  )
}

export default App
