import { defineStore } from 'pinia'
import axios from 'axios'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null,
    isAuthenticated: false
  }),
  actions: {
    async login(username, password) {
      try {
        const response = await axios.post('http://localhost:8000/api/login', {
          username,
          password
        })
        this.user = response.data.user
        this.isAuthenticated = true
        return { success: true }
      } catch (error) {
        return { success: false, message: error.response?.data?.detail || 'Error de conexión' }
      }
    },
    logout() {
      this.user = null
      this.isAuthenticated = false
    }
  }
})