import { useEffect, useState } from 'react'
import client from '../api/client'

export function useAlerts() {
  const [alerts, setAlerts] = useState([])
  const [loading, setLoading] = useState(true)

  const fetchAlerts = async () => {
    try {
      const response = await client.get('/alerts?limit=20')
      setAlerts(response.data)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchAlerts()
  }, [])

  return { alerts, loading, refetch: fetchAlerts }
}
