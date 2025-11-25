import { createRouter, createWebHistory } from 'vue-router'

// Pages
import Login from '../pages/Login.vue'
import Dashboard from '../pages/Dashboard.vue'
import UploadLab from '../pages/UploadLab.vue'
import UploadXray from '../pages/UploadXray.vue'
import DetailsLab from '../pages/DetailsLab.vue'
import DetailsXray from '../pages/DetailsXray.vue'
import DetailsPatients from '../pages/DetailsPatients.vue'

const routes = [
  { path: '/', redirect: '/login' },
  { path: '/login', name: 'Login', component: Login },
  { path: '/dashboard', name: 'Dashboard', component: Dashboard, meta: { requiresAuth: true } },
  { path: '/upload/lab', name: 'UploadLab', component: UploadLab, meta: { requiresAuth: true } },
  { path: '/upload/xray', name: 'UploadXray', component: UploadXray, meta: { requiresAuth: true } },
  { path: '/details/lab', name: 'DetailsLab', component: DetailsLab, meta: { requiresAuth: true } },
  { path: '/details/xray', name: 'DetailsXray', component: DetailsXray, meta: { requiresAuth: true } },
  { path: '/details/patients', name: 'DetailsPatients', component: DetailsPatients, meta: { requiresAuth: true } },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to, from, next) => {
  const isAuthenticated = localStorage.getItem('isAuthenticated')
  
  if (to.meta.requiresAuth && !isAuthenticated) {
    next('/login')
  } else if (to.path === '/login' && isAuthenticated) {
    next('/dashboard')
  } else {
    next()
  }
})

export default router
