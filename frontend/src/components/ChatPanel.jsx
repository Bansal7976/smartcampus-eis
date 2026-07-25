import { useState } from 'react'
import client from '../api/client'

const suggestions = ['What is the total energy wasted?', 'Show me the HIGH anomalies', 'What are our ESG metrics?', 'Why is weekday waste higher?']

function ChatPanel() {
  const [messages, setMessages] = useState([{ role: 'assistant', content: 'Ask me anything about campus energy performance.' }])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)

  const sendMessage = async (question) => {
    if (!question.trim()) return
    setMessages((prev) => [...prev, { role: 'user', content: question }])
    setLoading(true)
    try {
      const response = await client.post('/chat', { question })
      setMessages((prev) => [...prev, { role: 'assistant', content: response.data.answer }])
    } catch (err) {
      setMessages((prev) => [...prev, { role: 'assistant', content: 'AI chat is temporarily unavailable.' }])
    } finally {
      setLoading(false)
      setInput('')
    }
  }

  return (
    <div className="rounded-xl bg-[#1C1C1C] p-4 border border-[#252525] flex h-[70vh] flex-col">
      <div className="mb-3 text-sm text-[#888888]">AI Assistant</div>
      <div className="flex-1 space-y-3 overflow-y-auto rounded-lg bg-[#161616] p-3">
        {messages.map((msg, idx) => (
          <div key={idx} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
            <div className={`max-w-[80%] rounded-xl px-3 py-2 ${msg.role === 'user' ? 'bg-[#2D6A4F] text-[#E5E5E5]' : 'bg-[#1C1C1C] text-[#E5E5E5]'}`}>
              {msg.content}
            </div>
          </div>
        ))}
        {loading && <div className="text-[#95D5B2]">•••</div>}
      </div>
      <div className="mt-3 flex flex-wrap gap-2">
        {suggestions.map((s) => <button key={s} onClick={() => sendMessage(s)} className="rounded-full border border-[#252525] px-3 py-1 text-sm text-[#95D5B2]">{s}</button>)}
      </div>
      <div className="mt-3 flex gap-2">
        <input value={input} onChange={(e) => setInput(e.target.value)} onKeyDown={(e) => e.key === 'Enter' && sendMessage(input)} className="flex-1 rounded-lg border border-[#252525] bg-[#161616] px-3 py-2 text-sm" placeholder="Ask about energy waste or anomalies" />
        <button onClick={() => sendMessage(input)} className="rounded-lg bg-[#52B788] px-4 py-2 text-sm font-medium text-[#0F0F0F]">Send</button>
      </div>
    </div>
  )
}

export default ChatPanel
