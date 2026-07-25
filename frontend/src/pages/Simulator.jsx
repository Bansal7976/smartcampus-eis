import { useState } from 'react'
import client from '../api/client'

function Simulator() {
  const [form, setForm] = useState({
    classroom_waste_kwh: 28,
    generator_run_hours: 7.5,
    library_energy_kwh: 70,
    generator_co2_kg: 20.25,
  })
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)

  const applyPreset = (type) => {
    if (type === 'apr') {
      setForm({ classroom_waste_kwh: 196, generator_run_hours: 7.5, library_energy_kwh: 70, generator_co2_kg: 20 })
    } else {
      setForm({ classroom_waste_kwh: 28, generator_run_hours: 18, library_energy_kwh: 70, generator_co2_kg: 48.6 })
    }
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    try {
      await client.post('/readings', { ...form, room_id: 'CAMPUS-MAIN', day_type: 'Weekday', empty_classrooms_ac: 0, corridor_fixtures_on: 12, corridor_waste_kwh: 2.88, rolling_avg_7d: form.classroom_waste_kwh, is_occupied: true })
      const response = await client.post('/anomalies/detect', form)
      setResult(response.data)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="space-y-6">
      <div className="flex gap-3">
        <button onClick={() => applyPreset('apr')} className="rounded-lg bg-[#D97706] px-4 py-2 text-sm font-semibold text-[#E5E5E5]">🔴 Recreate Apr 15 Anomaly</button>
        <button onClick={() => applyPreset('may')} className="rounded-lg bg-[#0F766E] px-4 py-2 text-sm font-semibold text-[#E5E5E5]">🟡 Recreate May 1 Generator Spike</button>
      </div>
      <form onSubmit={handleSubmit} className="rounded-xl bg-[#1C1C1C] p-4 border border-[#252525] space-y-4">
        {['classroom_waste_kwh', 'generator_run_hours', 'library_energy_kwh', 'generator_co2_kg'].map((field) => (
          <div key={field}>
            <label className="mb-1 block text-sm text-[#888888]">{field.replace(/_/g, ' ')}</label>
            <input type="number" value={form[field]} onChange={(e) => setForm({ ...form, [field]: Number(e.target.value) })} className="w-full rounded-lg border border-[#252525] bg-[#161616] px-3 py-2 text-[#E5E5E5]" />
          </div>
        ))}
        <button type="submit" className="rounded-lg bg-[#52B788] px-4 py-2 text-sm font-semibold text-[#0F0F0F]">Run Simulation</button>
      </form>
      {loading && <div className="text-[#95D5B2]">Evaluating anomaly…</div>}
      {result && (
        <div className="rounded-xl bg-[#1C1C1C] p-4 border border-[#252525] space-y-3">
          <div className="flex items-center gap-3">
            <span className={`rounded-full px-3 py-1 text-sm ${result.anomaly_flag ? 'bg-red-900 text-red-300' : 'bg-[#1B4332] text-[#95D5B2]'}`}>{result.anomaly_flag ? 'YES' : 'NO'}</span>
            <span className={`rounded-full px-3 py-1 text-sm ${result.severity === 'HIGH' ? 'bg-red-900 text-red-300' : result.severity === 'MEDIUM' ? 'bg-amber-900 text-amber-300' : 'bg-teal-900 text-teal-300'}`}>{result.severity}</span>
          </div>
          <div className="text-sm text-[#888888]">Confidence score</div>
          <div className="h-2 rounded-full bg-[#252525]">
            <div className="h-2 rounded-full bg-[#52B788]" style={{ width: `${Math.min(100, result.confidence_score * 100)}%` }} />
          </div>
          <div className="text-sm">Root cause: <span className="text-[#95D5B2]">{result.root_cause}</span></div>
          <div className="rounded-lg bg-[#161616] p-3 text-sm text-[#E5E5E5]">{result.recommended_action}</div>
          <div className="text-sm text-[#888888]">Alert channel: <span className="text-[#95D5B2]">{result.alert_channel}</span></div>
        </div>
      )}
    </div>
  )
}

export default Simulator
