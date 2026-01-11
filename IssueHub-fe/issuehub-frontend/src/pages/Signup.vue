<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import api from '@/api/client'

const router = useRouter()

const name = ref('')
const email = ref('')
const password = ref('')
const loading = ref(false)
const error = ref('')
const success = ref('')

const submit = async () => {
  error.value = ''
  success.value = ''
  loading.value = true

  try {
    await api.post('/auth/signup/', {
      name: name.value,
      email: email.value,
      password: password.value,
    })

    success.value = 'Account created successfully. Please login.'
    setTimeout(() => router.push('/login'), 1000)
  } catch (err) {
    error.value =
      err.response?.data?.error?.message ||
      'Signup failed. Please try again.'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div
    style="
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      background: #f3f4f6;
      padding: 16px;
    "
  >
    <form
      @submit.prevent="submit"
      style="
        width: 100%;
        max-width: 380px;
        background: #ff9966;
        padding: 24px;
        border-radius: 8px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.1);
      "
    >
      <h1
        style="
          font-size: 24px;
          font-weight: 700;
          margin-bottom: 20px;
          text-align: center;
        "
      >
        Create an Account
      </h1>

      <label style="font-size: 14px; font-weight: 600;">Name</label>
      <input
        v-model="name"
        type="text"
        required
        placeholder="Your name"
        style="
          width: 100%;
          margin-top: 6px;
          margin-bottom: 16px;
          padding: 10px;
          border: 1px solid #ccc;
          border-radius: 4px;
        "
      />

      <label style="font-size: 14px; font-weight: 600;">Email</label>
      <input
        v-model="email"
        type="email"
        required
        placeholder="you@example.com"
        style="
          width: 100%;
          margin-top: 6px;
          margin-bottom: 16px;
          padding: 10px;
          border: 1px solid #ccc;
          border-radius: 4px;
        "
      />

      <label style="font-size: 14px; font-weight: 600;">Password</label>
      <input
        v-model="password"
        type="password"
        required
        placeholder="••••••••"
        style="
          width: 100%;
          margin-top: 6px;
          margin-bottom: 16px;
          padding: 10px;
          border: 1px solid #ccc;
          border-radius: 4px;
        "
      />

      <p
        v-if="error"
        style="color: #dc2626; font-size: 14px; margin-bottom: 12px;"
      >
        {{ error }}
      </p>

      <p
        v-if="success"
        style="color: #16a34a; font-size: 14px; margin-bottom: 12px;"
      >
        {{ success }}
      </p>

      <button
        type="submit"
        :disabled="loading"
        style="
          width: 100%;
          background: #16a34a;
          color: white;
          padding: 10px;
          border-radius: 4px;
          font-weight: 600;
          cursor: pointer;
        "
      >
        {{ loading ? 'Creating account…' : 'Sign Up' }}
      </button>

      <p style="font-size: 14px; text-align: center; margin-top: 16px;">
        Already have an account?
        <a href="/login" style="color: white; font-weight: 600;">
          Login
        </a>
      </p>
    </form>
  </div>
</template>
