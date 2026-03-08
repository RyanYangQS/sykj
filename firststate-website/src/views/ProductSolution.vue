<script setup>
import { Activity, BarChart3, Check, Cpu, Zap } from 'lucide-vue-next'
import { computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import siteData from '../data/site_data.json'

const route = useRoute()
const router = useRouter()
const productId = computed(() => route.params.id)

const product = computed(() => {
  return siteData.products.find(p => p.id === productId.value) || null
})

onMounted(() => {
  window.scrollTo(0, 0)
})
</script>

<template>
  <div class="bg-bg-primary min-h-screen pt-16">
    <div v-if="product">
      <!-- Hero -->
      <section class="relative h-[60vh] min-h-[500px] flex items-center overflow-hidden">
        <div class="absolute inset-0">
          <img :src="product.image" :alt="product.name" class="w-full h-full object-cover" />
          <div class="absolute inset-0 bg-gradient-to-r from-black/80 via-black/50 to-transparent"></div>
        </div>
        <div class="relative z-10 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 w-full">
          <div class="max-w-2xl">
            <div class="inline-block px-4 py-1.5 bg-primary-500/20 backdrop-blur-md border border-primary-500/30 text-primary-300 rounded-full text-sm font-semibold mb-6 tracking-wide uppercase">
              SageLink Product Series
            </div>
            <h1 class="text-4xl md:text-6xl font-bold text-white mb-6 leading-tight">{{ product.title }}</h1>
            <p class="text-xl text-gray-200 leading-relaxed">{{ product.description }}</p>
          </div>
        </div>
      </section>

      <!-- Features Grid -->
      <section class="py-24 bg-bg-primary">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div class="mb-16">
            <h2 class="text-3xl font-bold text-text-primary mb-4">核心功能特性</h2>
            <div class="w-20 h-1 bg-primary-500 rounded-full"></div>
          </div>
          
          <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
            <div 
              v-for="(feature, index) in product.features" 
              :key="index"
              class="bg-bg-secondary p-8 rounded-2xl shadow-sm hover:shadow-xl transition-all duration-300 hover:-translate-y-1 group"
            >
              <div class="w-12 h-12 bg-primary-50 dark:bg-primary-900/20 rounded-xl flex items-center justify-center text-primary-600 mb-6 group-hover:scale-110 transition-transform">
                <Check class="w-6 h-6" />
              </div>
              <h3 class="text-xl font-bold text-text-primary mb-3">{{ feature }}</h3>
              <p class="text-text-secondary">
                基于 SageLink 平台的深度集成能力，提供行业领先的{{ feature }}体验。
              </p>
            </div>
          </div>
        </div>
      </section>

      <!-- Technical Architecture (Placeholder) -->
      <section class="py-24 bg-bg-secondary">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div class="flex flex-col md:flex-row items-center gap-16">
            <div class="flex-1">
              <h2 class="text-3xl font-bold text-text-primary mb-6">技术架构优势</h2>
              <div class="space-y-6">
                <div class="flex items-start">
                  <Cpu class="w-6 h-6 text-primary-500 mt-1 mr-4" />
                  <div>
                    <h3 class="text-xl font-semibold text-text-primary mb-2">自主可控</h3>
                    <p class="text-text-secondary">核心算法与架构完全自主研发，拥有多项国家发明专利，安全可控。</p>
                  </div>
                </div>
                <div class="flex items-start">
                  <Zap class="w-6 h-6 text-primary-500 mt-1 mr-4" />
                  <div>
                    <h3 class="text-xl font-semibold text-text-primary mb-2">高性能</h3>
                    <p class="text-text-secondary">毫秒级实时响应，支持千万级数据点并发处理，满足工业级严苛要求。</p>
                  </div>
                </div>
                <div class="flex items-start">
                  <Activity class="w-6 h-6 text-primary-500 mt-1 mr-4" />
                  <div>
                    <h3 class="text-xl font-semibold text-text-primary mb-2">高可靠</h3>
                    <p class="text-text-secondary">分布式架构设计，支持故障自愈与热备冗余，保障系统 99.999% 可用性。</p>
                  </div>
                </div>
              </div>
            </div>
            <div class="flex-1 relative">
               <div class="aspect-square rounded-full bg-gradient-to-br from-primary-500/20 to-transparent absolute -top-10 -right-10 w-full h-full blur-3xl"></div>
               <div class="relative bg-bg-primary p-8 rounded-3xl shadow-xl">
                 <div class="space-y-4">
                   <div class="h-8 bg-gray-100 dark:bg-gray-800 rounded w-3/4"></div>
                   <div class="h-4 bg-gray-50 dark:bg-gray-800/50 rounded w-full"></div>
                   <div class="h-4 bg-gray-50 dark:bg-gray-800/50 rounded w-5/6"></div>
                   <div class="h-32 bg-primary-50 dark:bg-primary-900/10 rounded-xl border border-dashed border-primary-200 dark:border-primary-800 flex items-center justify-center text-primary-500">
                     <BarChart3 class="w-12 h-12 opacity-50" />
                   </div>
                 </div>
               </div>
            </div>
          </div>
        </div>
      </section>

      <!-- CTA -->
      <section class="py-20 bg-primary-900 text-white text-center">
        <div class="max-w-4xl mx-auto px-4">
          <h2 class="text-3xl font-bold mb-6">了解更多技术细节</h2>
          <p class="text-xl text-primary-100 mb-10">下载产品白皮书，或预约技术专家演示。</p>
          <div class="flex justify-center gap-4">
            <button @click="router.push('/contact')" class="px-8 py-4 bg-white text-primary-900 font-bold rounded-full hover:bg-gray-100 transition-colors shadow-lg">
              预约演示
            </button>
            <button @click="router.push('/products')" class="px-8 py-4 bg-transparent border border-white text-white font-bold rounded-full hover:bg-white/10 transition-colors">
              查看其他产品
            </button>
          </div>
        </div>
      </section>
    </div>
    
    <div v-else class="min-h-[50vh] flex items-center justify-center">
      <div class="text-center">
        <h2 class="text-2xl font-bold text-text-primary mb-4">产品不存在</h2>
        <button @click="router.push('/products')" class="text-primary-600 hover:underline">返回产品中心</button>
      </div>
    </div>
  </div>
</template>
