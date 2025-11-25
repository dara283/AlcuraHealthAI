<template>
  <div class="flex h-screen bg-gray-100 text-gray-900">
    <!-- Sidebar -->
    <aside class="w-64 bg-white border-r border-gray-200 flex flex-col">
      <div class="p-6 border-b border-gray-200">
        <h1 class="text-xl font-bold text-blue-700">Alcura Health</h1>
        <p class="text-sm text-gray-500">Admin Portal</p>
      </div>

      <nav class="flex-1 p-4 space-y-2">
        <router-link
          v-for="item in menuItems"
          :key="item.name"
          :to="item.route"
          class="block px-4 py-2 rounded-md hover:bg-blue-100 transition text-gray-700 font-medium"
          active-class="bg-blue-50 text-blue-600"
        >
          {{ item.name }}
        </router-link>
      </nav>

      <div class="p-4 border-t border-gray-200 text-sm text-gray-500">
        &copy; 2025 Alcura Health
      </div>
    </aside>

    <!-- Main Content -->
    <div class="flex-1 flex flex-col">
      <!-- Header -->
      <header class="bg-white shadow-sm p-4 flex justify-between items-center border-b border-gray-200">
        <h2 class="text-lg font-semibold text-gray-700">Welcome, Admin 👋</h2>
        <button
          @click="logout"
          class="bg-red-500 text-white text-sm px-4 py-2 rounded-md hover:bg-red-600 transition"
        >
          Logout
        </button>
      </header>

      <!-- Page Content -->
      <main class="flex-1 overflow-y-auto p-6">
        <router-view />
      </main>
    </div>
  </div>
</template>

<script setup>
const menuItems = [
  { name: 'Dashboard', route: '/' },
  { name: 'Upload Lab Results', route: '/upload-lab' },
  { name: 'Upload X-Rays', route: '/upload-xray' },
  { name: 'Patients', route: '/patients' },
  { name: 'Settings', route: '/settings' },
]

const logout = () => {
  console.log('Logging out...')
  // Placeholder for actual logout logic
}
</script>

<style scoped>
.router-link-active {
  font-weight: 600;
}
</style>
