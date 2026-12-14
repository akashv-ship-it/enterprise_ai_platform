import { useState } from 'react'
import api from '../services/api'

function CustomerChurn() {
  const [form, setForm] = useState({
    age: 25,
    tenure: 2,
    monthly_charges: 70,
    total_charges: 140,
    contract: 'Month-to-month'
  })

  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleChange = (e) => {
    const { name, value } = e.target

    setForm(prev => ({
      ...prev,
      [name]: name === 'contract' ? value : Number(value)
    }))
  }

  const predictChurn = async (e) => {
    e.preventDefault()

    setLoading(true)
    setError('')
    setResult(null)

    try {
      const response = await api.post('/predict/churn', {
        customer_data: form
      })

      setResult(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || 'Churn prediction failed.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="module-container">
      <form className="prediction-form" onSubmit={predictChurn}>
        {[
          { name: 'age', label: 'Customer Age' },
          { name: 'tenure', label: 'Tenure (Months)' },
          { name: 'monthly_charges', label: 'Monthly Charges' },
          { name: 'total_charges', label: 'Total Charges' }
        ].map(field => (
          <label key={field.name}>
            {field.label}
            <input
              type="number"
              name={field.name}
              value={form[field.name]}
              onChange={handleChange}
              min="0"
              required
            />
          </label>
        ))}

        <label>
          Contract
          <select
            name="contract"
            value={form.contract}
            onChange={handleChange}
          >
            <option>Month-to-month</option>
            <option>One year</option>
            <option>Two year</option>
          </select>
        </label>

        <button type="submit" disabled={loading}>
          {loading ? 'Predicting...' : 'Predict Churn'}
        </button>
      </form>

      {error && <p className="module-error">{error}</p>}

      {result && (
        <div className="analysis-result">
          <h2>Churn Prediction Result</h2>
          <pre>{JSON.stringify(result, null, 2)}</pre>
        </div>
      )}
    </div>
  )
}

export default CustomerChurn
