import { useEffect, useState } from 'react'
import client from '../api/client'
import ForecastChart from '../components/ForecastChart'

function Forecast() {
  const [data, setData] = useState([])
  useEffect(() => {
    client.get('/forecast/energy').then((res) => setData(res.data))
  }, [])

  const trend = data.length > 0 && data[data.length - 1].predicted > data[0].predicted ? 'increase' : 'decrease'

  return (
    <div className="space-y-6">
      <ForecastChart data={data} />
      <div className="rounded-xl bg-[#1C1C1C] p-4 border border-[#252525]">
        <div className="mb-3 text-sm text-[#888888]">14-day forecast table</div>
        <div className="overflow-hidden rounded-lg border border-[#252525]">
          <table className="min-w-full text-sm">
            <thead className="bg-[#161616] text-[#888888]">
              <tr>
                <th className="px-3 py-2 text-left">Date</th>
                <th className="px-3 py-2 text-left">Predicted kWh</th>
                <th className="px-3 py-2 text-left">Range</th>
              </tr>
            </thead>
            <tbody>
              {data.map((item) => (
                <tr key={item.date} className="border-t border-[#252525]">
                  <td className="px-3 py-2">{item.date}</td>
                  <td className="px-3 py-2">{item.predicted.toFixed(2)}</td>
                  <td className="px-3 py-2">{item.lower.toFixed(2)} – {item.upper.toFixed(2)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <div className="mt-4 rounded-lg bg-[#161616] p-3 text-sm text-[#95D5B2]">
          Based on historical patterns, classroom waste is forecast to <span className="font-semibold">{trend}</span> over the next 14 days.
        </div>
      </div>
    </div>
  )
}

export default Forecast
