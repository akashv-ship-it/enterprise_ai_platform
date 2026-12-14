import { useState } from 'react'
import api from '../services/api'

function RevenuePrediction() {
  const [form, setForm] = useState({
    marketing_spend: 50000,
    units_sold: 1000,
    discount: 10
  })

  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleChange = (e) => {
    const { name, value } = e.target

    setForm(prev => ({
      ...prev,
      [name]: Number(value)
    }))
  }

  const predictRevenue = async (e) => {
    e.preventDefault()

    setLoading(true)
    setError('')
    setResult(null)

    try {
      const response = await api.post('/predict/revenue', form)
      setResult(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || 'Revenue prediction failed.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="module-container">
      <form className="prediction-form" onSubmit={predictRevenue}>
        <label>
          Marketing Spend
          <input
            type="number"
            name="marketing_spend"
            value={form.marketing_spend}
            onChange={handleChange}
            min="0"
            required
          />
        </label>

        <label>
          Units Sold
          <input
            type="number"
            name="units_sold"
            value={form.units_sold}
            onChange={handleChange}
            min="0"
            required
          />
        </label>

        <label>
          Discount (%)
          <input
            type="number"
            name="discount"
            value={form.discount}
            onChange={handleChange}
            min="0"
            max="100"
            required
          />
        </label>

        <button type="submit" disabled={loading}>
          {loading ? 'Predicting...' : 'Predict Revenue'}
        </button>
      </form>

      {error && <p className="module-error">{error}</p>}

      {result && (
        <div className="analysis-result">
          <h2>Revenue Prediction Result</h2>
          <pre>{JSON.stringify(result, null, 2)}</pre>
        </div>
      )}
    </div>
  )
}

export default RevenuePrediction
