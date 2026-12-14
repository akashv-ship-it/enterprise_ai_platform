import { useState } from 'react'
import api from '../services/api'

function DocumentAnalyzer() {
  const [text, setText] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const analyzeDocument = async (e) => {
    e.preventDefault()

    if (!text.trim() || loading) return

    setLoading(true)
    setError('')
    setResult(null)

    try {
      const response = await api.post('/analyze/document', {
        text: text.trim()
      })

      setResult(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || 'Document analysis failed.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="module-container">
      <form className="analyzer-form" onSubmit={analyzeDocument}>
        <textarea
          value={text}
          onChange={e => setText(e.target.value)}
          placeholder="Paste your document content here..."
          rows={10}
          disabled={loading}
        />

        <button type="submit" disabled={loading || !text.trim()}>
          {loading ? 'Analyzing...' : 'Analyze Document'}
        </button>
      </form>

      {error && <p className="module-error">{error}</p>}

      {result && (
        <div className="analysis-result">
          <h2>Analysis Result</h2>
          <pre>{JSON.stringify(result, null, 2)}</pre>
        </div>
      )}
    </div>
  )
}

export default DocumentAnalyzer
