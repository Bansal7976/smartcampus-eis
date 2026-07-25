import { LayoutDashboard, AlertTriangle, Bell, FileText, TrendingUp, Zap, Bot } from 'lucide-react'

const navItems = [
  { label: 'Dashboard', path: '/', icon: LayoutDashboard },
  { label: 'Anomalies', path: '/anomalies', icon: AlertTriangle },
  { label: 'Alerts', path: '/alerts', icon: Bell },
  { label: 'Reports', path: '/reports', icon: FileText },
  { label: 'Forecast', path: '/forecast', icon: TrendingUp },
  { label: 'Simulator', path: '/simulator', icon: Zap },
  { label: 'AI Chat', path: '/chat', icon: Bot },
]

function Sidebar() {
  const location = window.location.pathname
  return (
    <aside className="w-60 h-full border-r border-[#252525] bg-[#161616] p-4 flex flex-col justify-between">
      <div>
        <div className="mb-8">
          <div className="text-[#52B788] font-semibold tracking-wide">EIS</div>
          <div className="text-xs text-[#888888]">SmartCampus</div>
        </div>
        <nav className="space-y-2">
          {navItems.map(({ label, path, icon: Icon }) => {
            const active = location === path
            return (
              <a key={path} href={path} className={`flex items-center gap-3 px-3 py-2 rounded-lg transition ${active ? 'border-l-2 border-[#52B788] bg-[#252525]' : 'text-[#E5E5E5] hover:bg-[#1C1C1C]'}`}>
                <Icon size={18} className={active ? 'text-[#52B788]' : 'text-[#95D5B2]'} />
                <span>{label}</span>
              </a>
            )
          })}
        </nav>
      </div>
      <div className="border-t border-[#252525] pt-4 text-sm">
        <div className="flex items-center gap-2 text-[#52B788]">
          <span className="h-2.5 w-2.5 rounded-full bg-[#52B788] animate-pulse" />
          <span>System Active</span>
        </div>
        <div className="mt-1 text-xs text-[#888888]">Detection every 5 min</div>
      </div>
    </aside>
  )
}

export default Sidebar
