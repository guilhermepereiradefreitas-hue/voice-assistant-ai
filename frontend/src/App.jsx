import { useState } from 'react'
import './index.css'

function App() {
  const [recording, setRecording] = useState(false)
  const [history, setHistory] = useState([])
  const [status, setStatus] = useState('Pronto')

  const handleRecord = async () => {
    try {
      setRecording(true)
      setStatus('Gravando...')

      const response = await fetch('http://localhost:8000/assistant/process-voice?duration=5', {
        method: 'POST'
      })

      setStatus('Processando...')
      const data = await response.json()

      setHistory(prev => [
        ...prev,
        { role: 'user', text: data.user_text },
        { role: 'assistant', text: data.assistant_text }
      ])

      // Play audio response
      const audio = new Audio('http://localhost:8000/assistant/audio-response')
      audio.play()

      setStatus('Pronto')
    } catch (error) {
      console.error(error)
      setStatus('Erro ao processar')
    } finally {
      setRecording(false)
    }
  }

  return (
    <div className="app-container">
      <h1>Voice Assistant AI</h1>

      <div className="history">
        {history.map((msg, i) => (
          <div key={i} className={`message ${msg.role}`}>
            {msg.text}
          </div>
        ))}
      </div>

      <button
        className={`record-btn ${recording ? 'recording' : ''}`}
        onClick={handleRecord}
        disabled={recording}
      >
        {recording ? '⏹' : '🎤'}
      </button>

      <div className="status">{status}</div>
    </div>
  )
}

export default App
