<template>
  <div class="p-8 bg-gray-50 min-h-screen">
    <div v-if="loading" class="text-gray-600">Loading data...</div>

    <div v-else>
      <div v-if="data.length === 0" class="text-gray-500">No records found.</div>

      <div v-else class="space-y-4">
        <div v-for="item in data" :key="item._id" class="bg-white p-6 rounded-lg shadow">
          <div class="flex justify-between items-start mb-4">
            <h3 class="text-lg font-semibold text-gray-900">{{ item.patient }}</h3>
            <span class="px-3 py-1 rounded-full text-sm font-medium" :class="{
              'bg-red-100 text-red-800': item.riskLevel === 'High',
              'bg-green-100 text-green-800': item.riskLevel === 'Normal'
            }">
              {{ item.riskLevel }} Risk
            </span>
          </div>
          
          <div class="grid grid-cols-3 gap-4 mb-4">
            <div class="text-sm">
              <span class="text-gray-600">Glucose:</span>
              <span class="font-medium ml-2">{{ item.glucose || 'N/A' }}</span>
            </div>
            <div class="text-sm">
              <span class="text-gray-600">Cholesterol:</span>
              <span class="font-medium ml-2">{{ item.cholesterol || 'N/A' }}</span>
            </div>
            <div class="text-sm">
              <span class="text-gray-600">RBC:</span>
              <span class="font-medium ml-2">{{ item.red_blood_cells || 'N/A' }}</span>
            </div>
          </div>
          
          <div v-if="item.diseasePredictions && item.diseasePredictions.length" class="mt-4 p-4 bg-blue-50 rounded-lg">
            <h4 class="text-sm font-semibold text-blue-900 mb-3">🤖 AI Disease Predictions:</h4>
            <div class="space-y-2">
              <div v-for="prediction in item.diseasePredictions" :key="prediction.disease" class="flex justify-between items-center">
                <span class="text-blue-800 font-medium">{{ prediction.disease }}</span>
                <div class="flex items-center space-x-2">
                  <span class="text-sm font-bold" :class="{
                    'text-red-600': prediction.severity === 'High',
                    'text-orange-600': prediction.severity === 'Medium', 
                    'text-green-600': prediction.severity === 'Low'
                  }">{{ prediction.probability }}%</span>
                  <span class="text-xs px-2 py-1 rounded" :class="{
                    'bg-red-100 text-red-700': prediction.severity === 'High',
                    'bg-orange-100 text-orange-700': prediction.severity === 'Medium',
                    'bg-green-100 text-green-700': prediction.severity === 'Low'
                  }">{{ prediction.severity }}</span>
                </div>
              </div>
            </div>
          </div>
          
          <div class="text-xs text-gray-500 mt-4">
            Analyzed: {{ new Date(item.createdAt).toLocaleString() }}
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import api from '../api'

const route = useRoute()
const type = route.params.type
const data = ref([])
const loading = ref(true)
const title = ref('')

const fetchData = async () => {
  loading.value = true
  const currentPath = route.path
  
  if (currentPath.includes('lab')) {
    title.value = 'Lab Results'
    try {
      const response = await fetch('http://localhost:5000/api/details/lab')
      data.value = await response.json()
    } catch (err) {
      console.error('Error fetching lab results:', err)
    }
  } else if (currentPath.includes('xray')) {
    title.value = 'X-Ray Results'
    try {
      const response = await fetch('http://localhost:5000/api/details/xray')
      data.value = await response.json()
    } catch (err) {
      console.error('Error fetching X-ray results:', err)
    }
  } else if (currentPath.includes('patients')) {
    title.value = 'Patient List'
    try {
      const response = await fetch('http://localhost:5000/api/details/patients')
      data.value = await response.json()
    } catch (err) {
      console.error('Error fetching patients:', err)
    }
  }
  
  loading.value = false
}

onMounted(() => {
  fetchData()
})
</script>
