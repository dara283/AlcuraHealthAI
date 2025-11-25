<template>
  <aside class="w-72 bg-gradient-to-b from-slate-800 to-slate-900 min-h-screen shadow-xl">
    <div class="p-6">
      <div class="flex items-center space-x-3 mb-8">
        <svg class="w-7 h-7" viewBox="0 0 24 24" fill="none">
          <path d="M12 2L2 7L12 12L22 7L12 2Z" fill="#60A5FA"/>
          <path d="M2 17L12 22L22 17" stroke="#60A5FA" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
          <path d="M2 12L12 17L22 12" stroke="#60A5FA" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>
        <div>
          <h2 class="text-xl font-bold text-white font-medical">Alcura</h2>
          <p class="text-sm text-gray-300">Clinical AI Health Assistance</p>
        </div>
      </div>
      
      <nav>
        <ul class="space-y-2">
          <li>
            <router-link to="/dashboard" class="block px-4 py-3 text-gray-300 hover:text-white transition-all duration-200 font-medium" active-class="text-blue-400">
              Dashboard
            </router-link>
          </li>
          
          <li>
            <router-link to="/upload/lab" class="block px-4 py-3 text-gray-300 hover:text-white transition-all duration-200 font-medium" active-class="text-blue-400">
              Lab Results Folder
            </router-link>
          </li>
          
          <li>
            <router-link to="/upload/xray" class="block px-4 py-3 text-gray-300 hover:text-white transition-all duration-200 font-medium" active-class="text-blue-400">
              X-Ray Images Folder
            </router-link>
          </li>
          
          <li>
            <router-link to="/details/lab" class="block px-4 py-3 text-gray-300 hover:text-white transition-all duration-200 font-medium" active-class="text-blue-400">
              Lab Analysis
            </router-link>
          </li>
          
          <li>
            <router-link to="/details/xray" class="block px-4 py-3 text-gray-300 hover:text-white transition-all duration-200 font-medium" active-class="text-blue-400">
              X-Ray Analysis
            </router-link>
          </li>
          
          <li>
            <router-link to="/details/patients" class="block px-4 py-3 text-gray-300 hover:text-white transition-all duration-200 font-medium" active-class="text-blue-400">
              Patient Records
            </router-link>
          </li>
        </ul>
      </nav>
    </div>
  </aside>
</template>
