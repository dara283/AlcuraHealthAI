<template>
  <div class="bg-white rounded-xl card-shadow-lg p-6">
    <h3 class="text-lg font-semibold text-gray-900 mb-4">Analysis Trends (Last 7 Days)</h3>
    <canvas ref="chartCanvas" width="400" height="200"></canvas>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Chart, registerables } from 'chart.js'

Chart.register(...registerables)

const chartCanvas = ref(null)

onMounted(() => {
  const ctx = chartCanvas.value.getContext('2d')
  
  // Mock data for demonstration
  const last7Days = []
  for (let i = 6; i >= 0; i--) {
    const date = new Date()
    date.setDate(date.getDate() - i)
    last7Days.push(date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' }))
  }
  
  new Chart(ctx, {
    type: 'line',
    data: {
      labels: last7Days,
      datasets: [
        {
          label: 'Lab Results',
          data: [12, 19, 8, 15, 22, 18, 25],
          borderColor: '#00a6a6',
          backgroundColor: 'rgba(0, 166, 166, 0.1)',
          tension: 0.4,
          fill: true
        },
        {
          label: 'X-Ray Scans',
          data: [8, 12, 15, 10, 18, 14, 20],
          borderColor: '#0066cc',
          backgroundColor: 'rgba(0, 102, 204, 0.1)',
          tension: 0.4,
          fill: true
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: {
          position: 'top',
          labels: {
            usePointStyle: true,
            font: {
              family: 'Inter',
              size: 12
            }
          }
        }
      },
      scales: {
        y: {
          beginAtZero: true,
          grid: {
            color: '#f3f4f6'
          },
          ticks: {
            font: {
              family: 'Inter',
              size: 11
            }
          }
        },
        x: {
          grid: {
            display: false
          },
          ticks: {
            font: {
              family: 'Inter',
              size: 11
            }
          }
        }
      }
    }
  })
})
</script>