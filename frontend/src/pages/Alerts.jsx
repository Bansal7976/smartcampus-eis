import { useEffect, useState } from 'react'
import { useAlerts } from '../hooks/useAlerts'
import AlertItem from '../components/AlertItem'

function Alerts() {
  const { alerts, loading, refetch } = useAlerts()
  const [visibleAlerts, setVisibleAlerts] = useState([])

  useEffect(() => {
    setVisibleAlerts(alerts)
  }, [alerts])

  if (loading) return <div className="text-[#888888]">Loading alerts…</div>

  return (
    <div className="space-y-4">
      {visibleAlerts.length === 0 ? (
        <div className="rounded-xl border border-[#252525] bg-[#1C1C1C] p-6 text-center text-[#95D5B2]">
          <span className="mr-2 inline-block h-2.5 w-2.5 rounded-full bg-[#52B788] animate-pulse" />
          No pending alerts. System is monitoring.
        </div>
      ) : (
        visibleAlerts.map((alert) => <AlertItem key={alert.id} alert={alert} onUpdated={() => refetch()} />)
      )}
    </div>
  )
}

export default Alerts
