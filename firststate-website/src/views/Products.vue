<script setup>
import { CheckCircle } from 'lucide-vue-next';
import { nextTick, onMounted, watch } from 'vue';
import { useRoute } from 'vue-router';
import siteData from '../data/site_data.json';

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

const products = siteData.products
const route = useRoute()

const scrollToProduct = () => {
  const id = route.params.id || route.hash.slice(1)
  if (id) {
    nextTick(() => {
      const element = document.getElementById(id)
      if (element) {
        element.scrollIntoView({ behavior: 'smooth', block: 'center' })
      }
    })
  }
}

onMounted(() => {
  scrollToProduct()
})

watch(() => route.params.id, scrollToProduct)
</script>

<template>
  <div class="bg-bg-primary min-h-screen">
    <div class="bg-primary-900 text-white py-24 relative overflow-hidden">
      <div class="absolute inset-0 bg-cover bg-center opacity-20" style="background-image: url('https://images.unsplash.com/photo-1550751827-4bd374c3f58b?q=80&w=2070&auto=format&fit=crop');"></div>
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        <h1 class="text-4xl md:text-5xl font-bold mb-6 text-white">产品中心</h1>
        <p class="text-xl text-gray-300 max-w-3xl leading-relaxed">
          融合数字孪生、边缘计算与知识图谱技术，打造工业互联网全栈解决方案。
        </p>
      </div>
    </div>

    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
      <div class="space-y-32">
        <div v-for="(product, index) in products" :key="product.id" :id="product.id" class="flex flex-col md:flex-row gap-16 items-center scroll-mt-32">
          <div class="flex-1 order-2 md:order-1" :class="{ 'md:order-2': index % 2 !== 0 }">
            <div class="rounded-2xl overflow-hidden shadow-2xl shadow-primary-900/10 group relative">
              <div class="aspect-video bg-gray-100 dark:bg-gray-800 relative overflow-hidden">
                <img 
                  :src="resolvePath(product.image)" 
                  :alt="product.name" 
                  class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105"
                />
                <!-- Overlay -->
                <div class="absolute inset-0 bg-gradient-to-t from-black/60 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex items-end p-6">
                  <span class="text-white font-medium">查看详情</span>
                </div>
              </div>
            </div>
          </div>
          
          <div class="flex-1 order-1 md:order-2" :class="{ 'md:order-1': index % 2 !== 0 }">
            <div class="inline-block px-4 py-1.5 bg-primary-50 dark:bg-primary-900/30 text-primary-600 rounded-full text-sm font-semibold mb-6 tracking-wide uppercase">
              {{ product.name }}
            </div>
            <h2 class="text-3xl md:text-4xl font-bold text-text-primary mb-6 leading-tight">{{ product.title }}</h2>
            <p class="text-text-secondary text-lg leading-relaxed mb-10">
              {{ product.description }}
            </p>
            
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-y-4 gap-x-8">
              <div v-for="feat in product.features" :key="feat" class="flex items-center">
                <CheckCircle class="w-5 h-5 text-primary-500 mr-3 flex-shrink-0" />
                <span class="text-text-primary font-medium">{{ feat }}</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
