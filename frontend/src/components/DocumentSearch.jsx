import { useState } from 'react'
import api from '../services/api'

function DocumentSearch() {
  const [query, setQuery] = useState('')
  const [results, setResults] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const searchDocuments = async (e) => {
    e.preventDefault()

    if (!query.trim() || loading) return

    setLoading(true)
    setError('')
    setResults([])

    try {
      const response = await api.post('/search', {
        query: query.trim(),
        limit: 5
      })

      setResults(response.data.results || [])
    } catch (err) {
      setError(err.response?.data?.detail || 'Document search failed.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="module-container">
      <form className="module-form" onSubmit={searchDocuments}>
        <input
          type="text"
          value={query}
          onChange={e => setQuery(e.target.value)}
          placeholder="Search your documents..."
          disabled={loading}
        />
        <button type="submit" disabled={loading || !query.trim()}>
          {loading ? 'Searching...' : 'Search'}
        </button>
      </form>

      {error && <p className="module-error">{error}</p>}

      <div className="search-results">
        {results.map((result, index) => (
          <div className="result-card" key={index}>
            <pre>{typeof result === 'string' ? result : JSON.stringify(result, null, 2)}</pre>
          </div>
        ))}

        {!loading && results.length === 0 && !error && (
          <p className="module-placeholder">Search results will appear here.</p>
        )}
      </div>
    </div>
  )
}

export default DocumentSearch
