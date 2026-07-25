import { useEffect, useState } from 'react'
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts'
import client from '../api/client'

function Reports() {
  const [weekly, setWeekly] = useState(null)
  const [monthly, setMonthly] = useState([])
  const [esg, setEsg] = useState(null)

  useEffect(() => {
    const load = async () => {
      const [weeklyRes, monthlyRes, esgRes] = await Promise.all([
        client.get('/reports/weekly'),
        client.get('/reports/monthly'),
        client.get('/reports/esg'),
      ])
      setWeekly(weeklyRes.data)
      setMonthly(monthlyRes.data)
      setEsg(esgRes.data)
    }
    load()
  }, [])

  return (
    <div className="space-y-6">
      <div className="grid gap-4 lg:grid-cols-2">
        <div className="rounded-xl bg-[#1C1C1C] p-4 border border-[#252525]">
          <div className="text-sm text-[#888888]">Weekly Summary</div>
          <div className="mt-4 space-y-2 text-sm">
            <div>kWh waste this week: <span className="text-[#52B788]">{weekly?.kwh_waste}</span></div>
            <div>Estimated saving: <span className="text-[#52B788]">{weekly?.kwh_saved_est}</span></div>
            <div>Anomalies: <span className="text-[#D97706]">{weekly?.anomalies}</span></div>
            <div>CO₂: <span className="text-[#0F766E]">{weekly?.co2_kg}</span></div>
          </div>
        </div>
        <div className="rounded-xl bg-[#1C1C1C] p-4 border border-[#252525]">
          <div className="text-sm text-[#888888]">Monthly Bar Chart</div>
          <div className="h-64 mt-3">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={monthly}>
                <CartesianGrid stroke="#252525" strokeDasharray="3 3" />
                <XAxis dataKey="month" tick={{ fill: '#888888' }} />
                <YAxis tick={{ fill: '#888888' }} />
                <Tooltip contentStyle={{ background: '#1C1C1C', border: '1px solid #252525' }} />
                <Bar dataKey="waste_kwh" fill="#52B788" />
                <Bar dataKey="co2_kg" fill="#D97706" />
                <Bar dataKey="avg_lib_kwh" fill="#0F766E" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>
      <div className="grid gap-4 lg:grid-cols-3">
        {['environmental', 'social', 'governance'].map((key) => (
          <div key={key} className="rounded-xl bg-[#1C1C1C] p-4 border border-[#252525]">
            <div className="rounded-t-xl bg-[#252525] p-3 text-sm font-semibold uppercase text-[#E5E5E5]">{key === 'environmental' ? 'E' : key === 'social' ? 'S' : 'G'}</div>
            <ul className="mt-3 space-y-2 text-sm text-[#888888]">
              {key === 'environmental' && esg?.environmental && Object.entries(esg.environmental).map(([k, v]) => <li key={k}>{k}: <span className="text-[#95D5B2]">{String(v)}</span></li>)}
              {key === 'social' && esg?.social && Object.entries(esg.social).map(([k, v]) => <li key={k}>{k}: <span className="text-[#95D5B2]">{String(v)}</span></li>)}
              {key === 'governance' && esg?.governance && Object.entries(esg.governance).map(([k, v]) => <li key={k}>{k}: <span className="text-[#95D5B2]">{String(v)}</span></li>)}
            </ul>
            <div className="mt-4 inline-flex rounded-full bg-[#1B4332] px-3 py-1 text-sm text-[#95D5B2]">NAAC Ready ✓</div>
          </div>
        ))}
      </div>
    </div>
  )
}

export default Reports
