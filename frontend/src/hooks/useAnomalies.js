import { useEffect, useState } from 'react'
import client from '../api/client'

export function useAnomalies() {
  const [anomalies, setAnomalies] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchAnomalies = async () => {
      try {
        const response = await client.get('/anomalies?limit=20')
        setAnomalies(response.data)
      } finally {
        setLoading(false)
      }
    }
    fetchAnomalies()
  }, [])

  return { anomalies, loading }
}
