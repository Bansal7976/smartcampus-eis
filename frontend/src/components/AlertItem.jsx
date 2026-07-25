import { Check, X } from 'lucide-react'
import { useState } from 'react'
import client from '../api/client'

function AlertItem({ alert, onUpdated }) {
  const [status, setStatus] = useState(alert.status)
  const isConfirmed = status === 'confirmed'
  const isDismissed = status === 'dismissed'

  const handleAction = async (action) => {
    try {
      await client.post(`/alerts/${alert.id}/${action}`)
      setStatus(action === 'confirm' ? 'confirmed' : 'dismissed')
      onUpdated?.()
    } catch (error) {
      console.error(error)
    }
  }

  return (
    <div className={`rounded-xl border border-[#252525] bg-[#1C1C1C] p-4 ${isDismissed ? 'opacity-60' : ''}`}>
      <div className="flex items-start justify-between gap-3">
        <div>
          <div className="flex items-center gap-2 text-sm text-[#888888]">
            <span className={`h-2.5 w-2.5 rounded-full ${isConfirmed ? 'bg-[#52B788]' : isDismissed ? 'bg-[#888888]' : 'bg-[#D97706]'}`} />
            {new Date(alert.created_at).toLocaleString()}
            <span className="rounded-full bg-[#252525] px-2 py-0.5 text-xs text-[#95D5B2]">{alert.channel}</span>
          </div>
          <div className="mt-2 text-sm text-[#E5E5E5]">{alert.message}</div>
        </div>
        <div className="flex items-center gap-2">
          {!isConfirmed && !isDismissed ? (
            <>
              <button onClick={() => handleAction('confirm')} className="rounded-full bg-[#1B4332] px-3 py-1 text-sm text-[#95D5B2]">✓ Confirm</button>
              <button onClick={() => handleAction('dismiss')} className="rounded-full bg-[#252525] px-3 py-1 text-sm text-[#888888]">✗ Dismiss</button>
            </>
          ) : (
            <span className={`rounded-full px-3 py-1 text-sm ${isConfirmed ? 'bg-[#1B4332] text-[#95D5B2]' : 'bg-[#252525] text-[#888888]'}`}>{isConfirmed ? 'Confirmed' : 'Dismissed'}</span>
          )}
        </div>
      </div>
    </div>
  )
}

export default AlertItem
