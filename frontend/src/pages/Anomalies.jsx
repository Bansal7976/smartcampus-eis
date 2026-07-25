import { useState, Fragment } from 'react'
import { useAnomalies } from '../hooks/useAnomalies'
import AnomalyBadge from '../components/AnomalyBadge'

const filters = ['All', 'HIGH', 'MEDIUM', 'LOW']

function Anomalies() {
  const { anomalies, loading } = useAnomalies()
  const [filter, setFilter] = useState('All')
  const [expandedId, setExpandedId] = useState(null)

  const visible = anomalies.filter((item) => filter === 'All' || item.severity === filter)

  if (loading) return <div className="text-[#888888]">Loading anomalies…</div>

  return (
    <div className="space-y-4">
      <div className="flex gap-2">
        {filters.map((item) => (
          <button key={item} onClick={() => setFilter(item)} className={`rounded-full px-3 py-1 text-sm ${filter === item ? 'bg-[#52B788] text-[#0F0F0F]' : 'bg-[#1C1C1C] text-[#E5E5E5]'}`}>
            {item}
          </button>
        ))}
      </div>
      <div className="overflow-hidden rounded-xl border border-[#252525] bg-[#1C1C1C]">
        <table className="min-w-full text-sm">
          <thead className="bg-[#161616] text-[#888888]">
            <tr>
              <th className="px-4 py-3 text-left">Date</th>
              <th className="px-4 py-3 text-left">Zone</th>
              <th className="px-4 py-3 text-left">kWh Waste</th>
              <th className="px-4 py-3 text-left">Generator Hrs</th>
              <th className="px-4 py-3 text-left">Severity</th>
              <th className="px-4 py-3 text-left">Root Cause</th>
              <th className="px-4 py-3 text-left">Action</th>
            </tr>
          </thead>
          <tbody>
            {visible.map((item) => (
              <Fragment key={item.id}>
                <tr onClick={() => setExpandedId(expandedId === item.id ? null : item.id)} className="cursor-pointer border-t border-[#252525] hover:bg-[#252525]">
                  <td className="px-4 py-3">{new Date(item.created_at).toLocaleDateString()}</td>
                  <td className="px-4 py-3">{item.room_id}</td>
                  <td className="px-4 py-3">{item.classroom_waste_kwh.toFixed(1)}</td>
                  <td className="px-4 py-3">{item.generator_run_hours.toFixed(1)}</td>
                  <td className="px-4 py-3"><AnomalyBadge severity={item.severity} /></td>
                  <td className="px-4 py-3">{item.root_cause}</td>
                  <td className="px-4 py-3">{item.recommended_action.slice(0, 60)}…</td>
                </tr>
                {expandedId === item.id && (
                  <tr className="border-t border-[#252525] bg-[#161616]">
                    <td colSpan="7" className="px-4 py-3 text-sm text-[#95D5B2]">
                      <div>{item.recommended_action}</div>
                      <div className="mt-2 text-[#888888]">Confidence: {item.confidence_score.toFixed(2)}</div>
                    </td>
                  </tr>
                )}
              </Fragment>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}

export default Anomalies
