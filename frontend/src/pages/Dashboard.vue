<template>
  <div class="p-8 bg-gray-50 min-h-screen">
    <!-- Header Section -->
    <div class="mb-8">
      <div class="inline-flex items-center space-x-2 bg-green-50 px-3 py-1 rounded-full">
        <div class="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
        <span class="text-sm font-medium text-green-700">AI System Online</span>
      </div>
    </div>

    <!-- Key Metrics Cards -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
      <!-- Total Patients -->
      <div class="bg-white rounded-lg card-shadow p-6">
        <p class="text-sm font-medium text-gray-600 mb-2">Total Patients</p>
        <p class="text-3xl font-bold text-gray-900">{{ summary.totalPatients }}</p>
        <p class="text-sm text-gray-500 mt-1">Active patient records</p>
      </div>

      <!-- Lab Results -->
      <div class="bg-white rounded-lg card-shadow p-6">
        <p class="text-sm font-medium text-gray-600 mb-2">Lab Results</p>
        <p class="text-3xl font-bold text-gray-900">{{ summary.totalLabs }}</p>
        <p class="text-sm" :class="summary.abnormalLabs > 0 ? 'text-red-600' : 'text-gray-500'" v-if="summary.abnormalLabs > 0">{{ summary.abnormalLabs }} require attention</p>
        <p class="text-sm text-gray-500" v-else>All results normal</p>
      </div>

      <!-- X-Ray Scans -->
      <div class="bg-white rounded-lg card-shadow p-6">
        <p class="text-sm font-medium text-gray-600 mb-2">X-Ray Scans</p>
        <p class="text-3xl font-bold text-gray-900">{{ summary.totalXrays }}</p>
        <p class="text-sm" :class="summary.abnormalXrays > 0 ? 'text-red-600' : 'text-gray-500'" v-if="summary.abnormalXrays > 0">{{ summary.abnormalXrays }} flagged for review</p>
        <p class="text-sm text-gray-500" v-else>All scans normal</p>
      </div>

      <!-- AI Analysis -->
      <div class="bg-white rounded-lg card-shadow p-6">
        <p class="text-sm font-medium text-gray-600 mb-2">Total Analyses</p>
        <p class="text-3xl font-bold text-gray-900">{{ summary.totalLabs + summary.totalXrays }}</p>
        <p class="text-sm text-gray-500 mt-1">Processed by AI system</p>
      </div>
    </div>

    <!-- Risk Distribution Chart -->
    <div class="mb-8">
      <RiskChart :data="{
        high: summary.abnormalLabs + summary.abnormalXrays,
        normal: (summary.totalLabs + summary.totalXrays) - (summary.abnormalLabs + summary.abnormalXrays),
        total: summary.totalLabs + summary.totalXrays
      }" />
    </div>

    <!-- Recent Activity -->
    <div class="bg-white rounded-xl card-shadow-lg p-6">
      <div class="flex items-center justify-between mb-6">
        <h3 class="text-lg font-semibold text-gray-900">Recent Analysis Activity</h3>
        <router-link to="/details/lab" class="text-blue-600 hover:text-blue-700 text-sm font-medium">View All</router-link>
      </div>
      
      <div class="space-y-4">
        <div class="flex items-center space-x-4 p-4 bg-blue-50 rounded-lg border border-blue-200">
          <div class="w-10 h-10 bg-blue-100 rounded-full flex items-center justify-center">
            <svg class="w-5 h-5 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z"></path>
            </svg>
          </div>
          <div class="flex-1">
            <p class="text-sm font-medium text-gray-900">🤖 AI Disease Prediction Available</p>
            <p class="text-xs text-blue-600">Upload lab results to see AI-powered disease predictions with probability scores</p>
          </div>
        </div>
        
        <div class="flex items-center space-x-4 p-4 bg-gray-50 rounded-lg">
          <div class="w-10 h-10 bg-green-100 rounded-full flex items-center justify-center">
            <svg class="w-5 h-5 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path>
            </svg>
          </div>
          <div class="flex-1">
            <p class="text-sm font-medium text-gray-900">System ready for analysis</p>
            <p class="text-xs text-gray-500">Connect folders or upload files to start AI analysis</p>
          </div>
        </div>
        
        <div class="flex items-center space-x-4 p-4 bg-gray-50 rounded-lg">
          <div class="w-10 h-10 bg-purple-100 rounded-full flex items-center justify-center">
            <svg class="w-5 h-5 text-purple-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path>
            </svg>
          </div>
          <div class="flex-1">
            <p class="text-sm font-medium text-gray-900">View detailed predictions in Lab Analysis</p>
            <p class="text-xs text-gray-500">Click "Lab Analysis" in sidebar to see disease predictions</p>
          </div>
        </div>
      </div>
    </div>

    <!-- Loading and Error States -->
    <div v-if="loading" class="flex items-center justify-center py-12">
      <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600"></div>
      <span class="ml-3 text-gray-600">Loading dashboard data...</span>
    </div>
    
    <div v-if="error" class="bg-red-50 border border-red-200 rounded-lg p-4 mt-6">
      <div class="flex items-center">
        <svg class="w-5 h-5 text-red-600 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path>
        </svg>
        <span class="text-red-800 font-medium">{{ error }}</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import RiskChart from '../components/RiskChart.vue'

const summary = ref({
  totalPatients: 0,
  totalLabs: 0,
  totalXrays: 0,
  atRisk: 0,
  abnormalLabs: 0,
  abnormalXrays: 0,
})

const loading = ref(false)
const error = ref('')

const fetchSummary = async () => {
  loading.value = true
  error.value = ''
  try {
    const response = await fetch('http://localhost:5000/api/dashboard-summary')
    if (!response.ok) throw new Error('Failed to fetch')
    const data = await response.json()
    summary.value = data
  } catch (err) {
    console.error(err)
    error.value = 'Failed to fetch dashboard summary.'
    // Fallback to mock data if API fails
    summary.value = {
      totalPatients: 0,
      totalLabs: 0,
      totalXrays: 0,
      atRisk: 0,
      abnormalLabs: 0,
      abnormalXrays: 0,
    }
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchSummary()
})
</script>
