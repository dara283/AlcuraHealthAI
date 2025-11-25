<template>
  <header class="bg-white border-b border-gray-200 px-6 py-4 card-shadow">
    <div class="flex justify-between items-center">
      <h1 class="text-2xl font-bold text-gray-900 font-medical">{{ pageTitle }}</h1>
      
      <div class="flex items-center space-x-3">
        <div class="text-right">
          <p class="text-sm font-medium text-gray-900">{{ username }}</p>
          <p class="text-xs text-gray-500">Healthcare Professional</p>
        </div>
        <button @click="logout" class="px-3 py-1 text-sm text-red-600 hover:text-red-700 border border-red-300 rounded">
          Logout
        </button>
      </div>
    </div>
  </header>
</template>

<script setup>
import { computed, ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter()
const username = ref('Admin')

onMounted(() => {
  username.value = localStorage.getItem('username') || 'Admin'
})

const logout = () => {
  localStorage.removeItem('isAuthenticated')
  localStorage.removeItem('username')
  router.push('/login')
}

const pageTitle = computed(() => {
  const path = route.path
  
  if (path === '/' || path === '/dashboard') return 'Medical Analytics Dashboard'
  if (path === '/upload/lab') return 'Connect Lab Results Folder'
  if (path === '/upload/xray') return 'Connect X-Ray Images Folder'
  if (path === '/details/lab') return 'Lab Analysis Results'
  if (path === '/details/xray') return 'X-Ray Analysis Results'
  if (path === '/details/patients') return 'Patient Overview'
  
  return 'Alcura Clinical AI'
})
</script>
