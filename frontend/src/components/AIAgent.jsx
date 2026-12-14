import { useState } from 'react'
import api from '../services/api'

function AIAgent() {
  const [goal, setGoal] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const [sessionId] = useState(() => crypto.randomUUID())

  const runAgent = async (e) => {
    e.preventDefault()

    if (!goal.trim() || loading) return

    setLoading(true)
    setError('')
    setResult(null)

    try {
      const response = await api.post('/agent/run', {
        session_id: sessionId,
        goal: goal.trim()
      })

      setResult(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || 'AI Agent execution failed.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="module-container">
      <form className="analyzer-form" onSubmit={runAgent}>
        <textarea
          value={goal}
          onChange={e => setGoal(e.target.value)}
          placeholder="Describe the task for AI Agent..."
          rows={6}
          disabled={loading}
        />

        <button type="submit" disabled={loading || !goal.trim()}>
          {loading ? 'Running Agent...' : 'Run AI Agent'}
        </button>
      </form>

      {error && <p className="module-error">{error}</p>}

      {result && (
        <div className="analysis-result">
          <h2>AI Agent Result</h2>
          <pre>{JSON.stringify(result, null, 2)}</pre>
        </div>
      )}
    </div>
  )
}

export default AIAgent
