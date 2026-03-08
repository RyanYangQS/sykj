<script setup>
import { ref, onMounted } from 'vue'
import { Sun, Moon, TreePine } from 'lucide-vue-next'

const currentTheme = ref('default')

const themes = [
  { name: 'default', icon: Sun, label: '科技蓝' },
  { name: 'dark', icon: Moon, label: '深空黑' },
  { name: 'forest', icon: TreePine, label: '生态绿' },
]

const setTheme = (theme) => {
  currentTheme.value = theme
  document.documentElement.setAttribute('data-theme', theme)
  localStorage.setItem('theme', theme)
}

const cycleTheme = () => {
  const currentIndex = themes.findIndex(t => t.name === currentTheme.value)
  const nextIndex = (currentIndex + 1) % themes.length
  setTheme(themes[nextIndex].name)
}

onMounted(() => {
  const savedTheme = localStorage.getItem('theme') || 'default'
  setTheme(savedTheme)
})
</script>

<template>
  <button 
    @click="cycleTheme"
    class="p-2 rounded-full transition-colors duration-200 hover:bg-white/10 flex items-center justify-center"
    :title="themes.find(t => t.name === currentTheme)?.label"
  >
    <component 
      :is="themes.find(t => t.name === currentTheme)?.icon" 
      class="w-5 h-5"
    />
  </button>
</template>
