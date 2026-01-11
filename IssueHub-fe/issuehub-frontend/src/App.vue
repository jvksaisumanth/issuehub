<script setup>
  import { useAuthStore } from '@/store/auth'
  import Navbar from '@/components/Navbar.vue'

  const auth = useAuthStore()
</script>

<template>
  <Navbar v-if="auth.token" />
<router-view />
</template>

<style scoped>
.logo {
  height: 6em;
  padding: 1.5em;
  will-change: filter;
  transition: filter 300ms;
}
.logo:hover {
  filter: drop-shadow(0 0 2em #646cffaa);
}
.logo.vue:hover {
  filter: drop-shadow(0 0 2em #42b883aa);
}
</style>
