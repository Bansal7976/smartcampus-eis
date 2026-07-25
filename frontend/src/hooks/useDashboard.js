import { useEffect, useState } from 'react'
import client from '../api/client'

export function useDashboard() {
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  const fetchData = async () => {
    try {
      const response = await client.get('/dashboard/summary')
      setData(response.data)
    } catch (err) {
      setError('Unable to load dashboard data')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchData()
    const interval = setInterval(fetchData, 60000)
    return () => clearInterval(interval)
  }, [])

  return { data, loading, error, refetch: fetchData }
}
