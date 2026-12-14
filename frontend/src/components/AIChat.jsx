import { useState } from 'react'
import api from '../services/api'

function AIChat() {
  const [message, setMessage] = useState('')
  const [messages, setMessages] = useState([])
  const [loading, setLoading] = useState(false)

  const [sessionId] = useState(() => crypto.randomUUID())

  const sendMessage = async (e) => {
    e.preventDefault()

    if (!message.trim() || loading) return

    const userMessage = message
    setMessages(prev => [...prev, { role: 'user', text: userMessage }])
    setMessage('')
    setLoading(true)

    try {
      const response = await api.post('/chat', {
        session_id: sessionId,
        message: userMessage
      })

      setMessages(prev => [
        ...prev,
        { role: 'assistant', text: response.data.answer }
      ])
    } catch (error) {
      setMessages(prev => [
        ...prev,
        {
          role: 'assistant',
          text: error.response?.data?.detail || 'Unable to connect to AI Chat.'
        }
      ])
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="chat-container">
      <div className="chat-messages">
        {messages.length === 0 && (
          <p className="chat-placeholder">Ask anything about your company.</p>
        )}

        {messages.map((item, index) => (
          <div key={index} className={`chat-message ${item.role}`}>
            <strong>{item.role === 'user' ? 'You' : 'AI Assistant'}</strong>
            <p>{item.text}</p>
          </div>
        ))}

        {loading && <p className="chat-loading">AI is thinking...</p>}
      </div>

      <form className="chat-form" onSubmit={sendMessage}>
        <input
          type="text"
          value={message}
          onChange={e => setMessage(e.target.value)}
          placeholder="Type your message..."
          disabled={loading}
        />
        <button type="submit" disabled={loading || !message.trim()}>
          Send
        </button>
      </form>
    </div>
  )
}

export default AIChat
