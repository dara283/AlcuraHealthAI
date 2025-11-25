<template>
  <div class="p-8 min-h-screen bg-gray-50">
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div v-for="xray in xrayResults" :key="xray.id" class="bg-white rounded-lg shadow-md p-4 hover:shadow-lg transition cursor-pointer">
        <img :src="xray.filePath" alt="X-Ray" class="w-full h-48 object-cover rounded-md mb-4"/>
        <p class="text-sm text-gray-700 font-medium">Patient ID: {{ xray.patient }}</p>
        <p class="text-sm" :class="xray.riskLevel === 'High' ? 'text-red-600' : 'text-green-600'">Risk: {{ xray.riskLevel }}</p>
        <p class="text-xs text-gray-500">Source: X-Ray</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../api'

const xrayResults = ref([])

onMounted(async () => {
  try {
    const res = await api.get('/xray-results') // Backend endpoint to fetch X-ray results
    xrayResults.value = res.data
  } catch (err) {
    console.error('Error fetching X-ray results:', err)
  }
})
</script>
