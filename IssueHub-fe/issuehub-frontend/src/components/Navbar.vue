<script setup>
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/store/auth'

const router = useRouter()
const auth = useAuthStore()

const logout = () => {
  auth.logout()
  router.push('/login')
}
</script>

<template>
  <div
    style="
      height: 56px;
      background: #111827;
      color: white;
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 0 16px;
    "
  >
    <strong style="cursor: pointer" @click="router.push('/')">
      IssueHub
    </strong>

    <div style="display: flex; align-items: center; gap: 12px;">
      <span style="font-size: 14px;">
        {{ auth.user?.name || auth.user?.email }}
      </span>

      <button
        @click="logout"
        style="
          background: #dc2626;
          color: white;
          padding: 6px 12px;
          border-radius: 4px;
          font-size: 14px;
          cursor: pointer;
        "
      >
        Logout
      </button>
    </div>
  </div>
</template>
