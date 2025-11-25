<template>
  <div class="bg-white rounded-xl card-shadow-lg p-6">
    <h3 class="text-lg font-semibold text-gray-900 mb-4">Risk Level Distribution</h3>
    <div class="relative h-80">
      <canvas ref="chartCanvas"></canvas>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { Chart, registerables } from 'chart.js'

Chart.register(...registerables)

const props = defineProps({
  data: {
    type: Object,
    default: () => ({
      high: 0,
      normal: 0,
      total: 0
    })
  }
})

const chartCanvas = ref(null)
let chartInstance = null

const createChart = () => {
  if (chartInstance) {
    chartInstance.destroy()
  }

  const ctx = chartCanvas.value.getContext('2d')
  
  chartInstance = new Chart(ctx, {
    type: 'doughnut',
    data: {
      labels: ['High Risk', 'Normal', 'Pending'],
      datasets: [{
        data: [
          props.data.high || 0,
          props.data.normal || 0,
          Math.max(0, props.data.total - (props.data.high + props.data.normal))
        ],
        backgroundColor: [
          '#e74c3c',
          '#00cc66',
          '#e5e7eb'
        ],
        borderWidth: 0,
        cutout: '70%'
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: {
          position: 'bottom',
          labels: {
            padding: 20,
            usePointStyle: true,
            font: {
              family: 'Inter',
              size: 14
            }
          }
        }
      }
    }
  })
}

onMounted(() => {
  createChart()
})

watch(() => props.data, () => {
  createChart()
}, { deep: true })
</script>