import { createRouter, createWebHistory } from 'vue-router'

import Login from '@/pages/Login.vue'
import Signup from '@/pages/Signup.vue'
import Projects from '@/pages/Projects.vue'
import ProjectIssues from '@/pages/ProjectIssues.vue'
import IssueDetail from '@/pages/IssueDetail.vue'


const routes = [
  { path: '/login', component: Login },
  { path: '/signup', component: Signup },
  { path: '/', component: Projects },
  { path: '/projects/:id', component: ProjectIssues },
  { path: '/issues/:id', component: IssueDetail },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router

import { useAuthStore } from '@/store/auth'

router.beforeEach(async (to) => {
  const auth = useAuthStore()

  if (!auth.user && auth.token) {
    try {
      await auth.fetchMe()
    } catch {
      auth.logout()
      return '/login'
    }
  }

  if (to.meta.requiresAuth && !auth.token) {
    return '/login'
  }

  if (to.meta.guest && auth.token) {
    return '/'
  }
})
