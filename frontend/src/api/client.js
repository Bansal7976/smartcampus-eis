import axios from 'axios'

const client = axios.create({
  baseURL: 'http://localhost:8000/api',
  timeout: 30000,
})

client.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('[EIS API Error]', error.response?.status, error.response?.data || error.message)
    return Promise.reject(error)
  },
)

export default client
