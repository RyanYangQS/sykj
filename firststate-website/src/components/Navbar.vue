<script setup>
import { ChevronDown, Menu, X } from 'lucide-vue-next'
import { onMounted, onUnmounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import siteData from '../data/site_data.json'
import ThemeToggle from './ThemeToggle.vue'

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

const isOpen = ref(false)
const isScrolled = ref(false)
const route = useRoute()

const navigation = siteData.nav

const toggleMenu = () => {
  isOpen.value = !isOpen.value
}

const handleScroll = () => {
  isScrolled.value = window.scrollY > 20
}

const isActive = (item) => {
  if (item.link === '/') {
    return route.path === '/'
  }
  return route.path.startsWith(item.link)
}

onMounted(() => {
  window.addEventListener('scroll', handleScroll)
})

onUnmounted(() => {
  window.removeEventListener('scroll', handleScroll)
})
</script>

<template>
  <nav 
    class="fixed w-full z-50 transition-all duration-300"
    :class="[isScrolled ? 'bg-bg-primary/95 backdrop-blur-sm shadow-md py-2' : 'bg-white/95 backdrop-blur-sm shadow-sm py-4 dark:bg-bg-primary/95']"
  >
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex justify-between items-center h-16">
        <!-- Logo -->
        <div class="flex-shrink-0 flex items-center group cursor-pointer" @click="$router.push('/')">
          <!-- Logo Image -->
          <img 
            :src="resolvePath('/logo.png')" 
            alt="首域科技 First State Technology" 
            class="h-10 w-auto object-contain transition-transform duration-300 hover:scale-105"
          />
        </div>

        <!-- Desktop Menu -->
        <div class="hidden md:flex items-center space-x-1">
          <template v-for="item in navigation" :key="item.name">
            <div class="relative group px-4 py-2">
              <router-link 
                :to="item.link" 
                class="font-medium text-sm transition-colors duration-200 relative z-10 flex items-center"
                :class="[isActive(item) ? 'text-primary-600 font-bold' : 'text-text-primary group-hover:text-primary-600']"
              >
                {{ item.name }}
                <!-- Chevron for dropdown -->
                <ChevronDown v-if="item.children" class="ml-1 w-4 h-4 opacity-50 group-hover:opacity-100 transition-opacity" />
              </router-link>
              
              <!-- Hover effect line -->
              <div 
                class="absolute bottom-0 left-0 w-full h-0.5 bg-primary-500 transform transition-transform duration-300 origin-center"
                :class="[isActive(item) ? 'scale-x-100' : 'scale-x-0 group-hover:scale-x-50']"
              ></div>

              <!-- Dropdown Menu -->
              <div 
                v-if="item.children"
                class="absolute left-1/2 transform -translate-x-1/2 top-full mt-0 w-48 bg-white dark:bg-gray-800 rounded-lg shadow-xl border border-gray-100 dark:border-gray-700 opacity-0 invisible group-hover:opacity-100 group-hover:visible transition-all duration-200 translate-y-2 group-hover:translate-y-0 z-50 overflow-hidden"
              >
                <div class="py-2">
                  <router-link 
                    v-for="child in item.children" 
                    :key="child.name"
                    :to="child.link"
                    class="block px-4 py-3 text-sm text-gray-700 dark:text-gray-200 hover:bg-primary-50 dark:hover:bg-primary-900/20 hover:text-primary-600 dark:hover:text-primary-400 transition-colors border-l-2 border-transparent hover:border-primary-500"
                  >
                    {{ child.name }}
                  </router-link>
                </div>
              </div>
            </div>
          </template>
          
          <!-- Theme Toggle -->
          <div class="ml-4 pl-4 text-text-primary">
            <ThemeToggle />
          </div>
        </div>

        <!-- Mobile Menu Button -->
        <div class="md:hidden flex items-center space-x-4">
          <div class="text-text-primary">
            <ThemeToggle />
          </div>
          <button @click="toggleMenu" class="focus:outline-none transition-transform active:scale-95 text-text-primary">
            <Menu v-if="!isOpen" class="h-6 w-6" />
            <X v-else class="h-6 w-6" />
          </button>
        </div>
      </div>
    </div>

    <!-- Mobile Menu -->
    <transition
      enter-active-class="transition duration-200 ease-out"
      enter-from-class="transform -translate-y-4 opacity-0"
      enter-to-class="transform translate-y-0 opacity-100"
      leave-active-class="transition duration-150 ease-in"
      leave-from-class="transform translate-y-0 opacity-100"
      leave-to-class="transform -translate-y-4 opacity-0"
    >
      <div v-show="isOpen" class="md:hidden bg-bg-primary shadow-lg absolute w-full border-t border-gray-100 dark:border-gray-800 max-h-[80vh] overflow-y-auto">
        <div class="px-4 pt-4 pb-6 space-y-2">
          <div v-for="item in navigation" :key="item.name">
            <router-link 
              :to="item.link"
              class="flex items-center justify-between px-4 py-3 rounded-lg text-base font-medium text-text-primary hover:text-primary-600 hover:bg-primary-50 dark:hover:bg-primary-900/20 transition-colors"
              @click="!item.children && (isOpen = false)"
            >
              {{ item.name }}
            </router-link>
            
            <!-- Mobile Submenu -->
            <div v-if="item.children" class="pl-8 space-y-1 mt-1 border-l-2 border-gray-100 dark:border-gray-800 ml-4">
              <router-link
                v-for="child in item.children"
                :key="child.name"
                :to="child.link"
                class="block px-4 py-2 text-sm text-text-secondary hover:text-primary-600 transition-colors"
                @click="isOpen = false"
              >
                {{ child.name }}
              </router-link>
            </div>
          </div>
        </div>
      </div>
    </transition>
  </nav>
</template>
