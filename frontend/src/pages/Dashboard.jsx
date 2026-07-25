import { Activity, AlertTriangle, Flame, Zap } from 'lucide-react'
import { useDashboard } from '../hooks/useDashboard'
import StatCard from '../components/StatCard'
import TrendChart from '../components/TrendChart'
import EnergyHeatmap from '../components/EnergyHeatmap'

function Dashboard() {
  const { data, loading, error } = useDashboard()

  if (loading) return <div className="text-[#888888]">Loading dashboard…</div>
  if (error) return <div className="text-[#D97706]">{error}</div>

  return (
    <div className="space-y-6">
      <div className="grid gap-4 md:grid-cols-4">
        <StatCard title="kWh Waste Today" value={Math.round(data?.avg_classroom_waste || 0)} unit="" trend={8} color="text-[#52B788]" icon={Activity} />
        <StatCard title="CO₂ Total (kg)" value={Math.round(data?.total_co2_kg || 0)} unit="" trend={2} color="text-[#D97706]" icon={Flame} />
        <StatCard title="Active Alerts" value={data?.active_alerts || 0} unit="" trend={-1} color="text-[#0F766E]" icon={AlertTriangle} />
        <StatCard title="Anomalies Detected" value={data?.anomaly_count || 0} unit="" trend={4} color="text-[#95D5B2]" icon={Zap} />
      </div>
      <div className="grid gap-6 xl:grid-cols-[7fr_3fr]">
        <TrendChart data={data?.trend || []} />
        <div className="rounded-xl bg-[#1C1C1C] p-4 border border-[#252525]">
          <div className="text-sm text-[#888888]">Top 3 anomalies</div>
          <div className="mt-4 space-y-3 text-sm">
            <div className="rounded-lg bg-[#161616] p-3">Apr 15 — Empty classrooms causing waste spike</div>
            <div className="rounded-lg bg-[#161616] p-3">May 1 — Generator overrun and CO₂ spike</div>
            <div className="rounded-lg bg-[#161616] p-3">Library occupancy anomaly trend</div>
          </div>
        </div>
      </div>
      <EnergyHeatmap data={data?.heatmap || []} />
    </div>
  )
}

export default Dashboard
