<template>
  <div class="p-8">
    <div class="bg-white shadow rounded p-6 max-w-lg">
      <div class="mb-6">
        <h3 class="text-lg font-semibold mb-2">Current Lab Folder</h3>
        <div class="p-3 bg-gray-100 rounded">
          {{ currentFolder || 'No folder selected' }}
        </div>
      </div>

      <button
        @click="selectFolder"
        class="w-full text-white py-3 rounded mb-4"
        style="background-color: #5A5FE6;"
        @mouseover="$event.target.style.backgroundColor = '#4F46E5'"
        @mouseout="$event.target.style.backgroundColor = '#5A5FE6'"
      >
        Select Lab Results Folder
      </button>

      <div v-if="currentFolder" class="mb-4">
        <button
          @click="startMonitoring"
          :disabled="isMonitoring"
          class="w-full bg-green-700 text-white py-2 rounded hover:bg-green-800 disabled:opacity-50"
        >
          {{ isMonitoring ? 'Monitoring Active' : 'Start Monitoring' }}
        </button>
      </div>

      <div v-if="isMonitoring" class="p-3 bg-green-100 text-green-700 rounded mb-4">
        ✅ Monitoring lab folder for new files...
      </div>

      <div class="text-sm text-gray-600">
        <h4 class="font-semibold mb-2">Instructions:</h4>
        <ul class="list-disc list-inside space-y-1">
          <li>Select your clinic's lab results folder</li>
          <li>System will monitor for new .json, .csv, or .txt files</li>
          <li>Files will be automatically analyzed by AI</li>
          <li>Results appear in the dashboard</li>
        </ul>
      </div>

      <div v-if="recentFiles.length > 0" class="mt-6">
        <h4 class="font-semibold mb-2">Recent Files Processed:</h4>
        <div class="space-y-2">
          <div v-for="file in recentFiles" :key="file.name" class="p-2 bg-gray-50 rounded text-sm">
            {{ file.name }} - {{ file.status }}
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const currentFolder = ref('')
const isMonitoring = ref(false)
const recentFiles = ref([])

const selectFolder = async () => {
  try {
    if (window.electronAPI) {
      const result = await window.electronAPI.selectFolder()
      if (result) {
        currentFolder.value = result
        localStorage.setItem('labFolder', result)
      }
    } else {
      const input = document.createElement('input')
      input.type = 'file'
      input.webkitdirectory = true
      input.onchange = (e) => {
        if (e.target.files.length > 0) {
          const folderPath = e.target.files[0].webkitRelativePath.split('/')[0]
          currentFolder.value = folderPath
          localStorage.setItem('labFolder', folderPath)
          processFiles(e.target.files)
        }
      }
      input.click()
    }
  } catch (error) {
    console.error('Error selecting folder:', error)
  }
}

const startMonitoring = async () => {
  try {
    const response = await fetch('http://localhost:5000/api/monitor/lab', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ folderPath: currentFolder.value })
    })
    
    if (response.ok) {
      isMonitoring.value = true
    }
  } catch (error) {
    console.error('Error starting monitoring:', error)
  }
}

const processFiles = async (files) => {
  for (let file of files) {
    if (file.name.endsWith('.json') || file.name.endsWith('.csv')) {
      try {
        const text = await file.text()
        let labData = {}
        
        if (file.name.endsWith('.json')) {
          labData = JSON.parse(text)
        } else if (file.name.endsWith('.csv')) {
          const lines = text.split('\n')
          if (lines.length > 1) {
            const values = lines[1].split(',')
            labData = {
              patient: values[0] || 'Unknown',
              glucose: parseFloat(values[1]) || 0,
              cholesterol: parseFloat(values[2]) || 0,
              red_blood_cells: parseFloat(values[3]) || 0
            }
          }
        }
        
        const formData = new FormData()
        formData.append('patient', labData.patient)
        formData.append('glucose', labData.glucose)
        formData.append('cholesterol', labData.cholesterol)
        formData.append('red_blood_cells', labData.red_blood_cells)
        
        const response = await fetch('http://localhost:5000/api/lab', {
          method: 'POST',
          body: formData
        })
        
        if (response.ok) {
          const result = await response.json()
          recentFiles.value.unshift({
            name: file.name,
            status: `Processed - Risk: ${result.riskLevel}`
          })
          if (recentFiles.value.length > 5) {
            recentFiles.value.pop()
          }
        }
      } catch (error) {
        console.error('Error processing file:', file.name, error)
        recentFiles.value.unshift({
          name: file.name,
          status: 'Error processing'
        })
      }
    }
  }
}

onMounted(() => {
  const savedFolder = localStorage.getItem('labFolder')
  if (savedFolder) {
    currentFolder.value = savedFolder
  }
  
  if (typeof window !== 'undefined' && window.electronAPI) {
    window.electronAPI.onFileProcessed((file) => {
      recentFiles.value.unshift(file)
      if (recentFiles.value.length > 5) {
        recentFiles.value.pop()
      }
    })
  }
})
</script>
