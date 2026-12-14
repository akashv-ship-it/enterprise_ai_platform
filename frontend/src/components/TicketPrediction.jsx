import { useState } from 'react'
import api from '../services/api'

function TicketPrediction() {
  const [ticket, setTicket] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const predictTicket = async (e) => {
    e.preventDefault()

    if (!ticket.trim() || loading) return

    setLoading(true)
    setError('')
    setResult(null)

    try {
      const response = await api.post('/predict/ticket', {
        text: ticket.trim()
      })

      setResult(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || 'Ticket prediction failed.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="module-container">
      <form className="analyzer-form" onSubmit={predictTicket}>
        <textarea
          value={ticket}
          onChange={e => setTicket(e.target.value)}
          placeholder="Enter customer support ticket..."
          rows={7}
          disabled={loading}
        />

        <button type="submit" disabled={loading || !ticket.trim()}>
          {loading ? 'Predicting...' : 'Predict Ticket'}
        </button>
      </form>

      {error && <p className="module-error">{error}</p>}

      {result && (
        <div className="analysis-result">
          <h2>Ticket Prediction Result</h2>
          <pre>{JSON.stringify(result, null, 2)}</pre>
        </div>
      )}
    </div>
  )
}

export default TicketPrediction
