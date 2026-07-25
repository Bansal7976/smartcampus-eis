import { ResponsiveContainer, ComposedChart, Area, Line, XAxis, YAxis, CartesianGrid, Tooltip } from 'recharts'

function TrendChart({ data }) {
  return (
    <div className="h-80 rounded-xl bg-[#1C1C1C] p-4 border border-[#252525]">
      <div className="mb-2 text-sm text-[#888888]">Classroom waste trend</div>
      <ResponsiveContainer width="100%" height="100%">
        <ComposedChart data={data || []}>
          <CartesianGrid stroke="#252525" strokeDasharray="3 3" />
          <XAxis dataKey="date" tick={{ fill: '#888888', fontSize: 12 }} />
          <YAxis label={{ value: 'kWh', angle: -90, position: 'insideLeft', fill: '#888888' }} tick={{ fill: '#888888', fontSize: 12 }} />
          <Tooltip contentStyle={{ background: '#1C1C1C', border: '1px solid #252525' }} />
          <Area dataKey="actual" fill="#2D6A4F" fillOpacity={0.2} stroke="#52B788" />
          <Line type="monotone" dataKey="rolling" stroke="#95D5B2" strokeDasharray="5 5" />
        </ComposedChart>
      </ResponsiveContainer>
    </div>
  )
}

export default TrendChart
