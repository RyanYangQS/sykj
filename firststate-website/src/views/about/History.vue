<script setup>
import siteData from '../../data/site_data.json';

const historyItems = siteData.about.history
</script>

<template>
  <div class="bg-bg-secondary min-h-screen pt-16">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
      <h1 class="text-4xl font-bold text-text-primary mb-16 text-center">发展历程</h1>
      
      <div class="relative">
        <!-- Center Vertical Line -->
        <div class="absolute left-1/2 transform -translate-x-1/2 h-full w-0.5 bg-gray-200 dark:bg-gray-700"></div>

        <div class="space-y-16">
          <div v-for="(item, index) in historyItems" :key="index" class="relative flex items-center justify-between group w-full">
            
            <!-- Left Side (Content OR Empty) -->
            <div class="w-5/12 flex justify-end">
               <div v-if="index % 2 === 0" class="bg-white dark:bg-slate-800 p-8 rounded-2xl shadow-lg w-full relative group-hover:-translate-y-1 transition-transform duration-300">
                  <div class="inline-block px-4 py-1 bg-primary-100 dark:bg-primary-900/40 text-primary-700 dark:text-primary-300 rounded-full text-sm font-bold mb-4">
                    {{ item.year }}
                  </div>
                  <h3 class="text-2xl font-bold text-gray-900 dark:text-white mb-4">{{ item.title }}</h3>
                  <p class="text-gray-600 dark:text-gray-300 leading-relaxed">{{ item.desc }}</p>
                  <!-- Arrow -->
                  <div class="absolute top-12 -right-2 w-4 h-4 bg-white dark:bg-slate-800 transform rotate-45 border-t border-r border-gray-100 dark:border-slate-700"></div>
               </div>
            </div>

            <!-- Center Dot -->
            <div class="absolute left-1/2 transform -translate-x-1/2 w-5 h-5 rounded-full bg-primary-500 border-4 border-white dark:border-slate-900 z-10 shadow-sm"></div>

            <!-- Right Side (Content OR Empty) -->
            <div class="w-5/12 flex justify-start">
               <div v-if="index % 2 !== 0" class="bg-white dark:bg-slate-800 p-8 rounded-2xl shadow-lg w-full relative group-hover:-translate-y-1 transition-transform duration-300">
                  <div class="inline-block px-4 py-1 bg-primary-100 dark:bg-primary-900/40 text-primary-700 dark:text-primary-300 rounded-full text-sm font-bold mb-4">
                    {{ item.year }}
                  </div>
                  <h3 class="text-2xl font-bold text-gray-900 dark:text-white mb-4">{{ item.title }}</h3>
                  <p class="text-gray-600 dark:text-gray-300 leading-relaxed">{{ item.desc }}</p>
                  <!-- Arrow -->
                  <div class="absolute top-12 -left-2 w-4 h-4 bg-white dark:bg-slate-800 transform -rotate-45 border-t border-l border-gray-100 dark:border-slate-700"></div>
               </div>
            </div>

          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.hide-scrollbar::-webkit-scrollbar {
  display: none;
}
.hide-scrollbar {
  -ms-overflow-style: none;
  scrollbar-width: none;
}
</style>
