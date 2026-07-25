import { ArrowUpRight, ArrowDownRight } from 'lucide-react'

function StatCard({ title, value, unit, trend, color, icon: Icon }) {
  return (
    <div className="rounded-xl bg-[#1C1C1C] p-4 border border-[#252525]">
      <div className="flex items-start justify-between">
        <div>
          <div className="text-sm text-[#888888]">{title}</div>
          <div className={`mt-2 text-2xl font-semibold ${color}`}>{value}{unit}</div>
        </div>
        <div className="rounded-full bg-[#252525] p-2">
          <Icon size={18} className={color} />
        </div>
      </div>
      {trend !== undefined && (
        <div className={`mt-3 inline-flex items-center gap-1 rounded-full px-2 py-1 text-xs ${trend >= 0 ? 'bg-[#1B4332] text-[#95D5B2]' : 'bg-[#3b1f10] text-[#D97706]'}`}>
          {trend >= 0 ? <ArrowUpRight size={14} /> : <ArrowDownRight size={14} />}
          {Math.abs(trend)}%
        </div>
      )}
    </div>
  )
}

export default StatCard
