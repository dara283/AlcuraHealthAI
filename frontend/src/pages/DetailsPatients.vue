<template>
  <div class="p-8 min-h-screen bg-gray-50">
    <div class="overflow-x-auto bg-white rounded-lg shadow-md p-4">
      <table class="min-w-full divide-y divide-gray-200">
        <thead>
          <tr class="bg-gray-100">
            <th class="px-6 py-3 text-left text-sm font-medium text-gray-700">Patient ID</th>
            <th class="px-6 py-3 text-left text-sm font-medium text-gray-700">Name</th>
            <th class="px-6 py-3 text-left text-sm font-medium text-gray-700">Total Lab Results</th>
            <th class="px-6 py-3 text-left text-sm font-medium text-gray-700">Total X-Rays</th>
            <th class="px-6 py-3 text-left text-sm font-medium text-gray-700">At Risk</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-gray-200">
          <tr v-for="patient in patients" :key="patient.id" class="hover:bg-gray-50 cursor-pointer">
            <td class="px-6 py-4 text-sm text-gray-900">{{ patient.id }}</td>
            <td class="px-6 py-4 text-sm text-gray-900">{{ patient.name }}</td>
            <td class="px-6 py-4 text-sm text-gray-900">{{ patient.labCount }}</td>
            <td class="px-6 py-4 text-sm text-gray-900">{{ patient.xrayCount }}</td>
            <td class="px-6 py-4 text-sm font-semibold" :class="patient.riskLevel === 'High' ? 'text-red-600' : 'text-green-600'">
              {{ patient.riskLevel }}
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../api'

const patients = ref([])

onMounted(async () => {
  try {
    const res = await api.get('/patients') // Backend endpoint to fetch patient overview
    patients.value = res.data
  } catch (err) {
    console.error('Error fetching patients:', err)
  }
})
</script>
