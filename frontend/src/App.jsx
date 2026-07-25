import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Sidebar from './components/Sidebar'
import Dashboard from './pages/Dashboard'
import Anomalies from './pages/Anomalies'
import Alerts from './pages/Alerts'
import Reports from './pages/Reports'
import Forecast from './pages/Forecast'
import Simulator from './pages/Simulator'
import AIChat from './pages/AIChat'

export default function App() {
  return (
    <BrowserRouter>
      <div className="flex h-screen bg-[#0F0F0F] text-[#E5E5E5] overflow-hidden">
        <Sidebar />
        <main className="flex-1 overflow-y-auto p-6">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/anomalies" element={<Anomalies />} />
            <Route path="/alerts" element={<Alerts />} />
            <Route path="/reports" element={<Reports />} />
            <Route path="/forecast" element={<Forecast />} />
            <Route path="/simulator" element={<Simulator />} />
            <Route path="/chat" element={<AIChat />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  )
}
