import { defineStore } from 'pinia'
import api from '@/api/client'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null,
    token: localStorage.getItem('token'),
  }),

  actions: {
    async login(email, password) {
      const res = await api.post('/auth/login/', { email, password })
      this.token = res.data.access
      localStorage.setItem('token', this.token)
      await this.fetchMe()
    },

    async fetchMe() {
      const res = await api.get('/me/')
      this.user = res.data
    },

    logout() {
      this.user = null
      this.token = null
      localStorage.removeItem('token')
    },
  },
})
