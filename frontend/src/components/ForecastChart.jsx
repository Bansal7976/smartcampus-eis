import { ResponsiveContainer, ComposedChart, Area, Line, XAxis, YAxis, CartesianGrid, Tooltip, ReferenceLine } from 'recharts'

function ForecastChart({ data }) {
  const mean = data?.reduce((sum, item) => sum + item.predicted, 0) / (data?.length || 1)
  return (
    <div className="h-80 rounded-xl bg-[#1C1C1C] p-4 border border-[#252525]">
      <div className="mb-2 text-sm text-[#888888]">AI Forecast — Next 14 Days</div>
      <ResponsiveContainer width="100%" height="100%">
        <ComposedChart data={data || []}>
          <CartesianGrid stroke="#252525" strokeDasharray="3 3" />
          <XAxis dataKey="date" tick={{ fill: '#888888', fontSize: 12 }} />
          <YAxis label={{ value: 'kWh', angle: -90, position: 'insideLeft', fill: '#888888' }} tick={{ fill: '#888888', fontSize: 12 }} />
          <Tooltip contentStyle={{ background: '#1C1C1C', border: '1px solid #252525' }} />
          <Area dataKey="upper" fill="#0F766E" fillOpacity={0.15} stroke="none" />
          <Area dataKey="lower" fill="#0F766E" fillOpacity={0.15} stroke="none" />
          <Line dataKey="predicted" stroke="#2D6A4F" strokeWidth={2} />
          <ReferenceLine y={mean} stroke="#95D5B2" strokeDasharray="4 4" />
        </ComposedChart>
      </ResponsiveContainer>
    </div>
  )
}

export default ForecastChart
