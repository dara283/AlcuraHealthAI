<template>
  <div class="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex items-center justify-center">
    <div class="bg-white p-8 rounded-xl shadow-lg w-full max-w-md">
      <div class="text-center mb-8">
        <h1 class="text-3xl font-bold text-gray-900 mb-2">AlcuraHealth AI</h1>
        <p class="text-gray-600">Healthcare Analytics Platform</p>
      </div>

      <form @submit.prevent="handleLogin" class="space-y-6">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-2">Username</label>
          <input
            v-model="username"
            type="text"
            required
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
            placeholder="Enter username"
          />
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-2">Password</label>
          <input
            v-model="password"
            type="password"
            required
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
            placeholder="Enter password"
          />
        </div>

        <button
          type="submit"
          :disabled="loading"
          class="w-full text-white py-3 rounded"
          style="background-color: #5A5FE6;"
          @mouseover="$event.target.style.backgroundColor = '#4F46E5'"
          @mouseout="$event.target.style.backgroundColor = '#5A5FE6'"
        >
          {{ loading ? 'Signing In...' : 'Sign In' }}
        </button>
      </form>

      <div v-if="error" class="mt-4 p-3 bg-red-50 border border-red-200 rounded-md">
        <p class="text-red-600 text-sm">{{ error }}</p>
      </div>

      <div class="mt-6 p-4 bg-gray-50 rounded-md">
        <p class="text-sm text-gray-600 font-medium mb-2">Demo Credentials:</p>
        <p class="text-xs text-gray-500">Username: <span class="font-mono">admin</span></p>
        <p class="text-xs text-gray-500">Password: <span class="font-mono">admin123</span></p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const username = ref('')
const password = ref('')
const loading = ref(false)
const error = ref('')

const handleLogin = async () => {
  loading.value = true
  error.value = ''

  // Simple demo authentication
  if (username.value === 'admin' && password.value === 'admin123') {
    localStorage.setItem('isAuthenticated', 'true')
    localStorage.setItem('username', username.value)
    router.push('/dashboard')
  } else {
    error.value = 'Invalid username or password'
  }
  
  loading.value = false
}
</script>