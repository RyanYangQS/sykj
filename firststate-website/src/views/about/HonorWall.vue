<script setup>
import { X, ZoomIn } from 'lucide-vue-next'
import { ref } from 'vue'
import siteData from '../../data/site_data.json'

const resolvePath = (path) => {
  if (!path) return ''
  if (path.startsWith('http') || path.startsWith('//')) return path
  const basePath = import.meta.env.BASE_URL
  if (basePath === '/') return path
  // Remove leading slash if path has it, to avoid double slashes if BASE_URL ends with slash
  const cleanPath = path.startsWith('/') ? path.slice(1) : path
  const cleanBase = basePath.endsWith('/') ? basePath : basePath + '/'
  return `${cleanBase}${cleanPath}`
}

const honors = siteData.about.honor_wall
const selectedImage = ref(null)

const openLightbox = (honor) => {
  selectedImage.value = honor
}

const closeLightbox = () => {
  selectedImage.value = null
}
</script>

<template>
  <div class="py-12 bg-white dark:bg-gray-900">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="text-center mb-12">
        <h2 class="text-3xl font-bold text-gray-900 dark:text-white mb-4">荣誉资质墙</h2>
        <p class="text-gray-500 dark:text-gray-400 max-w-2xl mx-auto">
          这一份份沉甸甸的荣誉，见证了首域科技在工业互联网领域的持续深耕与技术创新。
        </p>
      </div>

      <!-- Masonry Layout -->
      <div class="columns-1 sm:columns-2 lg:columns-3 gap-6 space-y-6">
        <div 
          v-for="honor in honors" 
          :key="honor.id" 
          class="break-inside-avoid relative group rounded-2xl overflow-hidden cursor-pointer shadow-md hover:shadow-xl transition-all duration-300 bg-gray-50 dark:bg-gray-800"
          @click="openLightbox(honor)"
        >
          <img 
            :src="resolvePath(honor.image)" 
            :alt="honor.title" 
            class="w-full h-auto object-cover transform group-hover:scale-105 transition-transform duration-500"
            loading="lazy"
          />
          <!-- Overlay -->
          <div class="absolute inset-0 bg-black/50 opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex flex-col items-center justify-center p-4 text-center">
            <ZoomIn class="text-white w-8 h-8 mb-2 opacity-0 group-hover:opacity-100 translate-y-4 group-hover:translate-y-0 transition-all duration-300 delay-75" />
            <h3 class="text-white font-medium text-lg opacity-0 group-hover:opacity-100 translate-y-4 group-hover:translate-y-0 transition-all duration-300 delay-100">
              {{ honor.title }}
            </h3>
          </div>
        </div>
      </div>
    </div>

    <!-- Lightbox Modal -->
    <transition
      enter-active-class="transition duration-300 ease-out"
      enter-from-class="opacity-0"
      enter-to-class="opacity-100"
      leave-active-class="transition duration-200 ease-in"
      leave-from-class="opacity-100"
      leave-to-class="opacity-0"
    >
      <div 
        v-if="selectedImage" 
        class="fixed inset-0 z-50 flex items-center justify-center bg-black/90 p-4"
        @click="closeLightbox"
      >
        <button 
          class="absolute top-4 right-4 text-white/70 hover:text-white p-2 rounded-full hover:bg-white/10 transition-colors"
          @click.stop="closeLightbox"
        >
          <X class="w-8 h-8" />
        </button>
        
        <div 
          class="relative max-w-5xl max-h-[90vh] w-full flex flex-col items-center"
          @click.stop
        >
          <img 
            :src="resolvePath(selectedImage.image)" 
            :alt="selectedImage.title" 
            class="max-w-full max-h-[80vh] object-contain rounded-lg shadow-2xl"
          />
          <h3 class="text-white text-xl font-medium mt-6 text-center">
            {{ selectedImage.title }}
          </h3>
        </div>
      </div>
    </transition>
  </div>
</template>

<style scoped>
/* Ensure gap consistency in columns */
.columns-1, .columns-2, .columns-3 {
  column-gap: 1.5rem; 
}
</style>