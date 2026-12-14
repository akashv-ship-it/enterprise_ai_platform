import { useEffect, useState } from 'react'
import api from './services/api'
import AIChat from './components/AIChat'
import DocumentSearch from './components/DocumentSearch'
import DocumentAnalyzer from './components/DocumentAnalyzer'
import CustomerChurn from './components/CustomerChurn'
import TicketPrediction from './components/TicketPrediction'
import RevenuePrediction from './components/RevenuePrediction'
import AIAgent from './components/AIAgent'
import './App.css'

function App() {
  const [health, setHealth] = useState('Checking...')
  const [activeTab, setActiveTab] = useState('Dashboard')

  useEffect(() => {
    api.get('/health')
      .then(() => setHealth('Connected'))
      .catch(() => setHealth('Disconnected'))
  }, [])

  const menu = [
    'Dashboard',
    'AI Chat',
    'Document Search',
    'Document Analyzer',
    'Customer Churn',
    'Ticket Prediction',
    'Revenue Prediction',
    'AI Agent'
  ]

  return (
    <div className="app-container">
      <aside className="sidebar">
        <h2>Enterprise AI</h2>
        <p className="sidebar-subtitle">Customer Intelligence</p>

        <nav>
          {menu.map(item => (
            <button
              key={item}
              className={activeTab === item ? 'nav-item active' : 'nav-item'}
              onClick={() => setActiveTab(item)}
            >
              {item}
            </button>
          ))}
        </nav>

        <div className="sidebar-status">
          <span className={health === 'Connected' ? 'status-dot' : 'status-dot offline'}></span>
          API: {health}
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div>
            <h1>{activeTab}</h1>
            <p>Enterprise AI Customer Intelligence Platform</p>
          </div>
          <div className="connection-badge">{health}</div>
        </header>

        {activeTab === 'Dashboard' ? (
          <>
            <section className="welcome-card">
              <h2>Welcome to Enterprise AI Platform</h2>
              <p>Manage customer intelligence, AI predictions and business operations from one place.</p>
            </section>

            <section className="stats-grid">
              {menu.slice(1).map(item => (
                <div className="stat-card" key={item}>
                  <h3>{item}</h3>
                  <p>Access {item.toLowerCase()} features.</p>
                  <button onClick={() => setActiveTab(item)}>Open Module</button>
                </div>
              ))}
            </section>
          </>
        ) : activeTab === 'AI Chat' ? (
          <AIChat />
        ) : activeTab === 'Document Search' ? (
          <DocumentSearch />
        ) : activeTab === 'Document Analyzer' ? (
          <DocumentAnalyzer />
        ) : activeTab === 'Customer Churn' ? (
          <CustomerChurn />
        ) : activeTab === 'Ticket Prediction' ? (
          <TicketPrediction />
        ) : activeTab === 'Revenue Prediction' ? (
          <RevenuePrediction />
        ) : activeTab === 'AI Agent' ? (
          <AIAgent />
        ) : null}
      </main>
    </div>
  )
}

export default App