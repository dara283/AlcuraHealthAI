<template>
  <div class="flex h-screen bg-gray-50 font-medical">
    <Sidebar v-if="showNavigation" />
    <main class="flex-1 flex flex-col overflow-hidden">
      <Header v-if="showNavigation" />
      <div class="flex-1 overflow-auto">
        <router-view />
      </div>
    </main>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import Sidebar from './components/Sidebar.vue'
import Header from './components/Header.vue'

const route = useRoute()
const showNavigation = computed(() => route.path !== '/login')
</script>
