import { useMemo } from 'react'

function EnergyHeatmap({ data }) {
  const cells = useMemo(() => {
    const rows = []
    const start = 0
    const values = data?.slice(start, start + 91) || []
    for (let row = 0; row < 7; row += 1) {
      const weekValues = values.slice(row * 13, row * 13 + 13)
      rows.push(weekValues)
    }
    return rows
  }, [data])

  const getColor = (value) => {
    if (!value) return '#161616'
    if (value < 20) return '#161616'
    if (value < 40) return '#1B4332'
    if (value < 70) return '#2D6A4F'
    if (value < 120) return '#52B788'
    return '#D97706'
  }

  const specialDates = ['2026-04-15', '2026-05-01']

  return (
    <div className="rounded-xl bg-[#1C1C1C] p-4 border border-[#252525]">
      <div className="mb-3 text-sm text-[#888888]">Energy Heatmap</div>
      <div className="grid grid-cols-13 gap-2" style={{ gridTemplateColumns: 'repeat(13, minmax(0, 1fr))' }}>
        {cells.flat().map((item, idx) => {
          const highlight = specialDates.includes(item?.date)
          return (
            <div key={idx} className="relative" title={`${item?.date || ''}: ${item?.value || 0} kWh`}>
              <div className="h-9 w-9 rounded-sm border" style={{ background: getColor(item?.value), borderColor: highlight ? '#D97706' : '#252525' }} />
            </div>
          )
        })}
      </div>
    </div>
  )
}

export default EnergyHeatmap
