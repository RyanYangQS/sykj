<script setup>
import { ArrowLeft, CheckCircle2 } from 'lucide-vue-next'
import { computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import siteData from '../data/site_data.json'

const route = useRoute()
const router = useRouter()
const industryId = computed(() => route.params.id)

const industry = computed(() => {
  return siteData.industry_details[industryId.value] || null
})

onMounted(() => {
  if (!industry.value) {
    // Handle not found if needed, or redirect
    // router.push('/industries')
  }
  window.scrollTo(0, 0)
})
</script>

<template>
  <div class="bg-bg-primary min-h-screen pt-16">
    <div v-if="industry">
      <!-- Hero Section -->
      <section class="relative h-[50vh] min-h-[400px] flex items-center justify-center overflow-hidden">
        <div class="absolute inset-0">
          <img :src="industry.image" :alt="industry.title" class="w-full h-full object-cover" />
          <div class="absolute inset-0 bg-black/60 backdrop-blur-sm"></div>
        </div>
        <div class="relative z-10 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <h1 class="text-4xl md:text-5xl font-bold text-white mb-6">{{ industry.title }}</h1>
          <p class="text-xl text-gray-200 max-w-3xl mx-auto font-light">{{ industry.subtitle }}</p>
        </div>
      </section>

      <!-- Content Section -->
      <section class="py-20">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <button 
            @click="router.push('/')" 
            class="flex items-center text-primary-600 hover:text-primary-700 font-medium mb-12 transition-colors group"
          >
            <ArrowLeft class="w-5 h-5 mr-2 transform group-hover:-translate-x-1 transition-transform" />
            返回首页
          </button>

          <div class="grid grid-cols-1 lg:grid-cols-2 gap-16 items-start">
            <div>
              <h2 class="text-3xl font-bold text-text-primary mb-8 relative inline-block">
                核心价值
                <span class="absolute bottom-0 left-0 w-full h-1 bg-primary-500 rounded-full"></span>
              </h2>
              <div class="prose prose-lg dark:prose-invert text-text-secondary">
                <p class="leading-relaxed">{{ industry.content }}</p>
              </div>
              
              <div class="mt-12 space-y-8">
                <div v-for="(highlight, index) in industry.highlights" :key="index" class="flex items-start">
                  <div class="flex-shrink-0 mt-1">
                    <CheckCircle2 class="w-6 h-6 text-primary-500" />
                  </div>
                  <div class="ml-4">
                    <h3 class="text-xl font-semibold text-text-primary mb-2">{{ highlight.title }}</h3>
                    <p class="text-text-secondary">{{ highlight.desc }}</p>
                  </div>
                </div>
              </div>
            </div>
            
            <div class="relative rounded-2xl overflow-hidden shadow-2xl lg:mt-12">
              <img :src="industry.image" :alt="industry.title" class="w-full h-auto object-cover transform hover:scale-105 transition-transform duration-700" />
              <div class="absolute inset-0 bg-gradient-to-tr from-primary-900/20 to-transparent pointer-events-none"></div>
            </div>
          </div>
        </div>
      </section>

      <!-- CTA -->
      <section class="py-20 bg-primary-900 text-white text-center">
        <div class="max-w-4xl mx-auto px-4">
          <h2 class="text-3xl font-bold mb-6">准备好开启数字化转型了吗？</h2>
          <p class="text-xl text-primary-100 mb-10">联系我们的专家团队，获取为您量身定制的行业解决方案。</p>
          <router-link to="/contact" class="inline-block px-8 py-4 bg-white text-primary-900 font-bold rounded-full hover:bg-gray-100 transition-colors shadow-lg">
            立即咨询
          </router-link>
        </div>
      </section>
    </div>
    
    <div v-else class="min-h-[50vh] flex items-center justify-center">
      <div class="text-center">
        <h2 class="text-2xl font-bold text-text-primary mb-4">内容建设中...</h2>
        <button @click="router.push('/')" class="text-primary-600 hover:underline">返回首页</button>
      </div>
    </div>
  </div>
</template>
