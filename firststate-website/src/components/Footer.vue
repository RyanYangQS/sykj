<script setup>
import { Mail, MapPin, Phone } from 'lucide-vue-next';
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

const company = siteData.company
const nav = siteData.nav
</script>

<template>
  <footer class="bg-primary-900 text-white pt-16 pb-8">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="grid grid-cols-1 md:grid-cols-4 gap-12">
        
        <!-- Company Info -->
        <div class="col-span-1 md:col-span-1">
          <!-- Logo in Footer -->
          <div class="mb-6 bg-white/95 p-3 rounded-lg inline-block">
             <img 
               :src="resolvePath('/logo.png')" 
               alt="首域科技 First State Technology" 
               class="h-8 w-auto object-contain"
             />
          </div>
          <p class="text-sm text-gray-300 mb-6 leading-relaxed">
            {{ company.description.substring(0, 80) }}...
          </p>
          <div class="flex space-x-4">
            <!-- Social Icons placeholder -->
          </div>
        </div>

        <!-- Quick Links -->
        <div>
          <h3 class="text-lg font-bold mb-6 text-white">快速链接</h3>
          <ul class="space-y-3">
            <li v-for="item in nav" :key="item.name">
              <router-link :to="item.link" class="text-sm text-gray-300 hover:text-white transition-colors">
                {{ item.name }}
              </router-link>
            </li>
          </ul>
        </div>

        <!-- Products -->
        <div>
          <h3 class="text-lg font-bold mb-6 text-white">核心产品</h3>
          <ul class="space-y-3">
            <li v-for="prod in siteData.products.slice(0, 4)" :key="prod.id">
              <router-link to="/products" class="text-sm text-gray-300 hover:text-white transition-colors">
                {{ prod.name }}
              </router-link>
            </li>
          </ul>
        </div>

        <!-- Contact -->
        <div>
          <h3 class="text-lg font-bold mb-6 text-white">联系方式</h3>
          <ul class="space-y-4">
            <li class="flex items-start">
              <MapPin class="h-5 w-5 text-primary-400 mr-3 mt-0.5 flex-shrink-0" />
              <span class="text-sm text-gray-300">{{ company.address }}</span>
            </li>
            <li class="flex items-center">
              <Phone class="h-5 w-5 text-primary-400 mr-3 flex-shrink-0" />
              <span class="text-sm text-gray-300">{{ company.phone }}</span>
            </li>
            <li class="flex items-center">
              <Mail class="h-5 w-5 text-primary-400 mr-3 flex-shrink-0" />
              <span class="text-sm text-gray-300">{{ company.email }}</span>
            </li>
          </ul>
        </div>
      </div>

      <div class="border-t border-white/10 mt-12 pt-8 text-center text-sm text-gray-400">
        <p>{{ company.copyright }}</p>
      </div>
    </div>
  </footer>
</template>
