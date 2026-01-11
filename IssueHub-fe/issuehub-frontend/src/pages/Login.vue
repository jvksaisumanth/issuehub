<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/store/auth'

const router = useRouter()
const auth = useAuthStore()

const email = ref('')
const password = ref('')
const loading = ref(false)
const error = ref('')
const showPassword = ref(false)

const submit = async () => {
  error.value = ''
  loading.value = true
  try {
    await auth.login(email.value, password.value)
    router.push('/')
  } catch (err) {
    error.value =
      err.response?.data?.error?.message ||
      'Invalid email or password'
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
        background: #ff66ff;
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
        Login to IssueHub
      </h1>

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

      <p v-if="error" style="color: #dc2626; font-size: 14px; margin-bottom: 12px;">
        {{ error }}
      </p>

      <button
        type="submit"
        :disabled="loading"
        style="
          width: 100%;
          background: #ff9966;
          color: white;
          padding: 10px;
          border-radius: 4px;
          font-weight: 600;
          cursor: pointer;
        "
      >
        {{ loading ? 'Logging in…' : 'Login' }}
      </button>

      <p style="font-size: 14px; text-align: center; margin-top: 16px;">
        Don’t have an account?
        <a href="/signup" style="color: #ff9966; font-weight: 600;">
          Sign up
        </a>
      </p>
    </form>
  </div>
</template>
