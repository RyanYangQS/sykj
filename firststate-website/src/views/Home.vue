<script setup>
import { BarChart, GaugeChart, GraphChart, LineChart, RadarChart, ScatterChart } from 'echarts/charts'
import { GridComponent, LegendComponent, TooltipComponent } from 'echarts/components'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { ArrowRight, ChevronDown, MonitorSmartphone, Scan, Share2, ShieldCheck } from 'lucide-vue-next'
import 'swiper/css'
import 'swiper/css/effect-fade'
import 'swiper/css/navigation'
import 'swiper/css/pagination'
import { Autoplay, EffectFade, Navigation, Pagination } from 'swiper/modules'
import { Swiper, SwiperSlide } from 'swiper/vue'
import { onMounted, onUnmounted, ref, shallowRef } from 'vue'
import VChart from 'vue-echarts'
import siteData from '../data/site_data.json'

// Helper function to resolve image paths with base URL
const resolvePath = (path) => {
  if (!path) return ''
  if (path.startsWith('http') || path.startsWith('//')) return path
  
  const base = import.meta.env.BASE_URL
  if (base === '/') return path
  
  const cleanPath = path.startsWith('/') ? path.slice(1) : path
  return `${base}${cleanPath}`
}

use([CanvasRenderer, LineChart, BarChart, GraphChart, RadarChart, GaugeChart, ScatterChart, GridComponent, TooltipComponent, LegendComponent])

const products = siteData.products
const news = siteData.news.slice(0, 3)
const slides = siteData.slides
const industries = siteData.industries

const modules = [Autoplay, EffectFade, Pagination, Navigation]

const scrollToContent = () => {
  const element = document.getElementById('features')
  element?.scrollIntoView({ behavior: 'smooth' })
}

// --- Chart Options ---

// 1. Graph Chart (Knowledge Graph)
const graphOption = ref({
  backgroundColor: 'transparent',
  tooltip: {},
  animationDurationUpdate: 1500,
  animationEasingUpdate: 'quinticInOut',
  series: [{
    type: 'graph',
    layout: 'force',
    force: { repulsion: 120, edgeLength: 60 },
    symbolSize: 30,
    roam: true,
    label: { show: true, color: '#e2e8f0', fontSize: 11 },
    edgeSymbol: ['circle', 'arrow'],
    edgeSymbolSize: [4, 10],
    edgeLabel: { fontSize: 20 },
    itemStyle: { 
      color: '#f97316',
      shadowBlur: 10,
      shadowColor: 'rgba(249, 115, 22, 0.5)'
    }, 
    lineStyle: { color: 'rgba(249, 115, 22, 0.4)', width: 2, curveness: 0.2 },
    data: [
      { name: '工业大脑', symbolSize: 50, itemStyle: { color: '#ea580c' } },
      { name: '故障诊断', symbolSize: 25 },
      { name: '预测维护', symbolSize: 25 },
      { name: '专家库', symbolSize: 35, itemStyle: { color: '#fb923c' } },
      { name: '知识推理', symbolSize: 28 },
      { name: '算法模型', symbolSize: 28 }
    ],
    links: [
      { source: '工业大脑', target: '故障诊断' },
      { source: '工业大脑', target: '预测维护' },
      { source: '专家库', target: '知识推理' },
      { source: '知识推理', target: '预测维护' },
      { source: '算法模型', target: '故障诊断' },
      { source: '专家库', target: '工业大脑' }
    ]
  }]
})

// 2. Scatter Chart (3D Digital Twin Simulation)
// Generate points on a sphere to simulate a 3D object
const generateSpherePoints = (radius, count) => {
  const points = []
  const goldenRatio = (1 + Math.sqrt(5)) / 2
  
  for (let i = 0; i < count; i++) {
    const theta = 2 * Math.PI * i / goldenRatio
    const phi = Math.acos(1 - 2 * (i + 0.5) / count)
    
    const x = radius * Math.sin(phi) * Math.cos(theta)
    const y = radius * Math.sin(phi) * Math.sin(theta)
    const z = radius * Math.cos(phi)
    
    points.push([x, y, z])
  }
  return points
}

const spherePoints = generateSpherePoints(10, 500)
let angle = 0

// Rotate points around Y axis and project to 2D
const calculateRotatedData = (angle) => {
  return spherePoints.map(point => {
    const [x, y, z] = point
    // Rotation around Y axis
    const rotX = x * Math.cos(angle) - z * Math.sin(angle)
    const rotZ = x * Math.sin(angle) + z * Math.cos(angle)
    
    // Simple projection (orthographic)
    // Map z to size/opacity to simulate depth
    return {
      value: [rotX, y],
      itemStyle: {
        opacity: (rotZ + 15) / 30, // Map z (-10 to 10) to opacity
        color: `rgba(6, 182, 212, ${(rotZ + 15) / 25})` // Cyan
      },
      symbolSize: (rotZ + 15) / 3
    }
  })
}

const scatterOption = shallowRef({
  backgroundColor: 'transparent',
  grid: { left: '10%', right: '10%', top: '10%', bottom: '10%' },
  xAxis: { show: false, min: -15, max: 15 },
  yAxis: { show: false, min: -15, max: 15 },
  series: [{
    type: 'scatter',
    symbol: 'circle',
    data: calculateRotatedData(0),
    animation: false // Disable internal animation for performance
  }]
})

let animationFrameId
const animate = () => {
  angle += 0.01
  const newData = calculateRotatedData(angle)
  
  // Directly update option to trigger re-render
  scatterOption.value = {
    ...scatterOption.value,
    series: [{
      ...scatterOption.value.series[0],
      data: newData
    }]
  }
  
  animationFrameId = requestAnimationFrame(animate)
}

onMounted(() => {
  animate()
})

onUnmounted(() => {
  if (animationFrameId) {
    cancelAnimationFrame(animationFrameId)
  }
})

// 3. Radar Chart (Full Connection / Edge Computing)
const radarOption = ref({
  backgroundColor: 'transparent',
  tooltip: {},
  radar: {
    indicator: [
      { name: '能效优化', max: 100 },
      { name: '响应速度', max: 100 },
      { name: '控制精度', max: 100 },
      { name: '安全性', max: 100 },
      { name: '稳定性', max: 100 },
    ],
    axisName: { color: '#94a3b8' },
    splitArea: { areaStyle: { color: ['rgba(16, 185, 129, 0.05)', 'rgba(16, 185, 129, 0.1)'] } }, // Emerald tint
    splitLine: { lineStyle: { color: 'rgba(148, 163, 184, 0.2)' } }
  },
  series: [{
    name: '管控能力',
    type: 'radar',
    symbol: 'none',
    lineStyle: { width: 2, color: '#10b981' },
    areaStyle: { color: 'rgba(16, 185, 129, 0.3)' },
    data: [{ value: [95, 98, 92, 96, 94], name: '智联智控' }]
  }]
})

// 4. Gauge Chart (Sensor)
const gaugeOption = ref({
  backgroundColor: 'transparent',
  series: [
    {
      type: 'gauge',
      startAngle: 180,
      endAngle: 0,
      min: 0,
      max: 100,
      splitNumber: 5,
      radius: '90%',
      center: ['50%', '60%'],
      itemStyle: { color: '#8b5cf6' }, // Purple
      progress: { show: true, roundCap: true, width: 8 },
      pointer: { show: false },
      axisLine: { roundCap: true, lineStyle: { width: 8, color: [[1, 'rgba(139, 92, 246, 0.1)']] } },
      axisTick: { show: false },
      splitLine: { show: false },
      axisLabel: { show: false },
      title: { show: false },
      detail: {
        backgroundColor: 'transparent',
        width: '60%',
        lineHeight: 40,
        height: 40,
        borderRadius: 8,
        offsetCenter: [0, '0%'],
        valueAnimation: true,
        formatter: function (value) {
          return '{value|' + value.toFixed(0) + '}{unit|ms}';
        },
        rich: {
          value: { fontSize: 24, fontWeight: 'bolder', color: '#8b5cf6' },
          unit: { fontSize: 12, color: '#94a3b8', padding: [0, 0, -8, 4] }
        }
      },
      data: [{ value: 12 }] // 12ms latency
    },
    {
      type: 'gauge',
      startAngle: 180,
      endAngle: 0,
      min: 0,
      max: 100,
      radius: '70%',
      center: ['50%', '60%'],
      itemStyle: { color: '#06b6d4' }, // Cyan
      progress: { show: true, roundCap: true, width: 6 },
      pointer: { show: false },
      axisLine: { roundCap: true, lineStyle: { width: 6, color: [[1, 'rgba(6, 182, 212, 0.1)']] } },
      axisTick: { show: false },
      splitLine: { show: false },
      axisLabel: { show: false },
      detail: { show: false },
      data: [{ value: 99 }] // 99% accuracy
    }
  ]
})

// Helper to get option by key
const getChartOption = (key) => {
  if (key === 'scatter') return scatterOption.value
  if (key === 'graph') return graphOption.value
  if (key === 'radar') return radarOption.value
  if (key === 'gauge') return gaugeOption.value
  return {}
}
</script>

<template>
  <div class="bg-bg-primary overflow-x-hidden">
    <!-- Hero Slider -->
    <section class="relative h-screen bg-gray-900 text-white overflow-hidden">
      <swiper
        :modules="modules"
        :slides-per-view="1"
        :autoplay="{ delay: 6000, disableOnInteraction: false }"
        :pagination="{ clickable: true }"
        :navigation="true"
        loop
        class="h-full w-full"
      >
        <swiper-slide v-for="slide in slides" :key="slide.id" class="relative">
          <!-- Background Image with Zoom Effect -->
          <div 
            class="absolute inset-0 bg-cover bg-center animate-ken-burns"
            :style="{ backgroundImage: `url(${resolvePath(slide.image)})` }"
          ></div>
          
          <!-- Modern Overlay -->
          <div class="absolute inset-0 bg-black/40"></div>
          
          <!-- Animated Grid Pattern -->
          <div 
            class="absolute inset-0 opacity-10 bg-repeat animate-slide-bg"
            :style="{ backgroundImage: `url(${resolvePath('/grid.svg')})` }"
          ></div>

          <!-- Content -->
          <div class="relative h-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col justify-center items-center text-center pt-20">
            <div class="max-w-5xl">
              <div class="hidden">
                <span class="w-2 h-2 rounded-full bg-primary-500 mr-2 animate-pulse"></span>
                工业互联网领军企业
              </div>
              
              <h1 class="text-5xl md:text-6xl font-bold tracking-tight mb-8 leading-tight text-white whitespace-pre-line text-shadow-lg">
                {{ slide.title }}
              </h1>
              
              <p class="text-2xl md:text-3xl text-gray-100 mb-12 leading-relaxed font-light max-w-3xl tracking-wider text-shadow">
                {{ slide.subtitle }}
              </p>
              
              <div class="flex flex-wrap gap-4 justify-center">
                <router-link 
                  :to="slide.link" 
                  class="group relative inline-flex items-center justify-center px-8 py-4 bg-primary-600 text-white font-semibold rounded-none overflow-hidden transition-all hover:bg-primary-700"
                >
                  <span class="absolute w-0 h-0 transition-all duration-500 ease-out bg-white rounded-full group-hover:w-56 group-hover:h-56 opacity-10"></span>
                  <span class="relative flex items-center">
                    {{ slide.buttonText }}
                    <ArrowRight class="ml-2 w-5 h-5 transition-transform group-hover:translate-x-1" />
                  </span>
                </router-link>
                
                <router-link 
                  to="/contact" 
                  class="group inline-flex items-center justify-center px-8 py-4 border border-white/20 text-white font-semibold rounded-none hover:bg-white/10 transition-all backdrop-blur-sm"
                >
                  联系我们要方案
                </router-link>
              </div>
            </div>
          </div>
        </swiper-slide>
      </swiper>

      <!-- Scroll Indicator -->
      <div 
        class="absolute bottom-10 left-1/2 transform -translate-x-1/2 z-20 cursor-pointer animate-bounce text-white/50 hover:text-white transition-colors"
        @click="scrollToContent"
      >
        <ChevronDown class="w-10 h-10" />
      </div>
    </section>

    <!-- Core Competencies (Merged Charts) -->
    <section id="features" class="py-24 bg-bg-secondary relative">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="text-center mb-16" v-motion-fade-visible>
          <span class="text-primary-600 font-bold tracking-widest uppercase text-sm mb-4 block">Core Competencies</span>
          <h2 class="text-3xl md:text-4xl font-bold text-text-primary mb-2">重新定义工业智能</h2>
          <p class="text-text-secondary max-w-2xl mx-auto text-lg">
            依托深厚的技术积累，我们构建了从感知、连接、分析到决策的完整技术闭环。
          </p>
          <div class="w-16 h-1 bg-primary-500 mx-auto mt-6 rounded-full"></div>
        </div>
        
        <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
          <!-- 1. 智联孪生 (Twin - 3D City Custom Chart) -->
          <router-link to="/products/twin" class="group relative overflow-hidden rounded-3xl bg-bg-primary p-8 shadow-sm hover:shadow-xl transition-all duration-300 hover:-translate-y-1 flex flex-col h-full min-h-[360px] cursor-pointer">
            
            <div class="flex justify-between items-start mb-6 z-10">
              <div>
                <h3 class="text-2xl font-bold text-text-primary mb-2 group-hover:text-primary-600 transition-colors">智联孪生</h3>
                <p class="text-text-secondary">新一代数字孪生</p>
              </div>
              <div class="w-12 h-12 bg-primary-50 dark:bg-primary-900/30 rounded-xl flex items-center justify-center text-primary-600">
                <MonitorSmartphone class="w-6 h-6" />
              </div>
            </div>
            <div class="flex-grow w-full h-full relative z-10 overflow-hidden rounded-2xl">
               <v-chart class="chart w-full h-full" :option="scatterOption" autoresize />
            </div>
          </router-link>

          <!-- 2. 智联传感 (Sensor - Gauge Chart) -->
          <router-link to="/products/sensor" class="group relative overflow-hidden rounded-3xl bg-bg-primary p-8 shadow-sm hover:shadow-xl transition-all duration-300 hover:-translate-y-1 flex flex-col h-full min-h-[360px] cursor-pointer">
            <div class="flex justify-between items-start mb-6 z-10">
              <div>
                <h3 class="text-2xl font-bold text-text-primary mb-2 group-hover:text-primary-600 transition-colors">智联传感</h3>
                <p class="text-text-secondary">机器视觉算法平台和智能检测仪</p>
              </div>
              <div class="w-12 h-12 bg-primary-50 dark:bg-primary-900/30 rounded-xl flex items-center justify-center text-primary-600">
                <Scan class="w-6 h-6" />
              </div>
            </div>
            <div class="flex-grow w-full h-full relative z-10">
              <v-chart class="chart w-full h-full" :option="gaugeOption" autoresize />
            </div>
            <!-- Decorative Element -->
            <div class="absolute bottom-4 right-4 opacity-10 transform rotate-12 pointer-events-none">
              <Scan class="w-32 h-32 text-primary-500" />
            </div>
          </router-link>

          <!-- 3. 智联智控 (Control - Radar Chart) -->
          <router-link to="/products/control" class="group relative overflow-hidden rounded-3xl bg-bg-primary p-8 shadow-sm hover:shadow-xl transition-all duration-300 hover:-translate-y-1 flex flex-col h-full min-h-[360px] cursor-pointer">
            <div class="flex justify-between items-start mb-6 z-10">
              <div>
                <h3 class="text-2xl font-bold text-text-primary mb-2 group-hover:text-primary-600 transition-colors">智联智控</h3>
                <p class="text-text-secondary">生产过程智能仿真和智能管控</p>
              </div>
              <div class="w-12 h-12 bg-primary-50 dark:bg-primary-900/30 rounded-xl flex items-center justify-center text-primary-600">
                <ShieldCheck class="w-6 h-6" />
              </div>
            </div>
            <div class="flex-grow w-full h-full relative z-10">
              <v-chart class="chart w-full h-full" :option="radarOption" autoresize />
            </div>
          </router-link>

          <!-- 4. 智联图谱 (Graph - Graph Chart) -->
          <router-link to="/products/graph" class="group relative overflow-hidden rounded-3xl bg-bg-primary p-8 shadow-sm hover:shadow-xl transition-all duration-300 hover:-translate-y-1 flex flex-col h-full min-h-[360px] cursor-pointer">
            <div class="flex justify-between items-start mb-6 z-10">
              <div>
                <h3 class="text-2xl font-bold text-text-primary mb-2 group-hover:text-primary-600 transition-colors">智联图谱</h3>
                <p class="text-text-secondary">设备故障诊断和智能图谱</p>
              </div>
              <div class="w-12 h-12 bg-primary-50 dark:bg-primary-900/30 rounded-xl flex items-center justify-center text-primary-600">
                <Share2 class="w-6 h-6" />
              </div>
            </div>
            <div class="flex-grow w-full h-full relative z-10">
              <v-chart class="chart w-full h-full" :option="graphOption" autoresize />
            </div>
          </router-link>
        </div>
      </div>
    </section>

    <!-- Interactive Products Preview -->
    <section class="py-32 bg-bg-primary overflow-hidden">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex flex-col md:flex-row justify-between items-end mb-20 gap-8">
          <div class="max-w-2xl" v-motion-slide-visible-once-left>
            <span class="text-primary-600 font-bold tracking-widest uppercase text-sm mb-4 block">Solutions</span>
            <h2 class="text-4xl md:text-5xl font-bold text-text-primary mb-6">全栈式解决方案</h2>
            <p class="text-text-secondary text-xl font-light">
              聚焦工业核心场景，提供标准化与定制化并重的全栈式服务，助力企业数字化转型。
            </p>
          </div>
          <router-link to="/products" class="hidden md:flex items-center px-6 py-3 border border-gray-100 dark:border-gray-800 bg-white dark:bg-gray-800/50 shadow-sm rounded-full text-text-primary font-medium hover:shadow-md transition-all group">
            查看全部方案 
            <ArrowRight class="ml-2 w-5 h-5 transform group-hover:translate-x-1 transition-transform" />
          </router-link>
        </div>

        <div class="grid grid-cols-1 gap-16">
          <div 
            v-for="(product, index) in products" 
            :key="product.id" 
            class="group relative"
            v-motion-slide-visible-once-bottom
            :delay="index * 150"
          >
            <div class="flex flex-col md:flex-row gap-8 md:gap-16 items-center" :class="{ 'md:flex-row-reverse': index % 2 !== 0 }">
              <!-- Image Side -->
              <div class="w-full md:w-1/2 relative">
                <div class="relative rounded-2xl overflow-hidden aspect-[4/3] shadow-2xl group-hover:shadow-[0_20px_50px_rgba(0,0,0,0.1)] transition-all duration-500">
                  <div class="absolute inset-0 bg-primary-900/10 group-hover:bg-transparent transition-colors z-10"></div>
                  <img 
                    :src="resolvePath(product.image)" 
                    :alt="product.name"
                    class="w-full h-full object-cover transform group-hover:scale-105 transition-transform duration-700"
                  />
                  
                  <!-- Floating Card Effect -->
                  <div class="absolute -bottom-6 -right-6 w-24 h-24 bg-white dark:bg-gray-800 rounded-xl shadow-lg z-20 flex items-center justify-center p-4 transform rotate-3 group-hover:rotate-6 transition-transform duration-500 hidden md:flex">
                     <span class="text-4xl font-bold text-primary-500">0{{ index + 1 }}</span>
                  </div>
                </div>
                <!-- Background Blob -->
                <div class="absolute -top-10 -left-10 w-full h-full bg-primary-100 dark:bg-primary-900/20 rounded-full blur-3xl -z-10 opacity-0 group-hover:opacity-100 transition-opacity duration-700"></div>
              </div>

              <!-- Content Side -->
              <div class="w-full md:w-1/2">
                <div class="inline-block px-4 py-1 bg-gray-100 dark:bg-gray-800 text-primary-600 dark:text-primary-400 rounded-full text-sm font-medium mb-6 tracking-wide uppercase">
                  {{ product.name }}
                </div>
                <h3 class="text-3xl md:text-4xl font-bold text-text-primary mb-6 leading-tight group-hover:text-primary-600 transition-colors">
                  {{ product.title }}
                </h3>
                <p class="text-text-secondary text-lg leading-relaxed mb-8 border-l-2 border-gray-200 dark:border-gray-700 pl-6">
                  {{ product.description }}
                </p>
                
                <ul class="grid grid-cols-1 sm:grid-cols-2 gap-4 mb-10">
                  <li v-for="feat in product.features.slice(0, 4)" :key="feat" class="flex items-center text-text-primary">
                    <div class="w-2 h-2 rounded-full bg-primary-500 mr-3"></div>
                    {{ feat }}
                  </li>
                </ul>

                <router-link :to="`/products/${product.id}`" class="text-primary-600 font-bold hover:text-primary-700 inline-flex items-center group/link">
                  深入了解
                  <span class="ml-2 w-8 h-[2px] bg-primary-600 group-hover/link:w-12 transition-all"></span>
                </router-link>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Industry Cases (Restored) -->
    <section class="py-24 bg-bg-secondary relative overflow-hidden">
      <div 
        class="absolute inset-0 opacity-5"
        :style="{ backgroundImage: `url(${resolvePath('/grid.svg')})` }"
      ></div>
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        <div class="text-center mb-16" v-motion-fade-visible>
          <span class="text-primary-600 font-bold tracking-widest uppercase text-sm mb-4 block">Case Studies</span>
          <h2 class="text-3xl md:text-4xl font-bold text-text-primary mb-6">行业应用案例</h2>
          <p class="text-text-secondary max-w-2xl mx-auto text-lg">
            深入垂直行业场景，打造标杆案例，赋能千行百业数字化转型。
          </p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 auto-rows-[300px]">
          <router-link 
            v-for="(industry, index) in industries" 
            :key="industry.name" 
            :to="`/industries/${industry.id}`"
            class="group relative rounded-2xl overflow-hidden cursor-pointer shadow-lg hover:shadow-2xl transition-all duration-500 block"
            :class="industry.span || 'col-span-1 row-span-1'"
            v-motion-slide-visible-once-bottom
            :delay="index * 100"
          >
            <!-- Background Image -->
            <div class="absolute inset-0">
              <img 
                :src="resolvePath(industry.image)" 
                :alt="industry.name" 
                class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-110"
              />
              <div class="absolute inset-0 bg-gradient-to-t from-black/90 via-black/40 to-transparent group-hover:via-black/60 transition-colors duration-500"></div>
            </div>
            
            <!-- Content -->
            <div class="absolute bottom-0 left-0 p-8 w-full transform translate-y-2 group-hover:translate-y-0 transition-transform duration-300">
              <div class="inline-flex items-center px-3 py-1 rounded-full bg-white/10 backdrop-blur-md text-white text-xs font-medium mb-4 shadow-sm border border-white/10">
                <span class="w-1.5 h-1.5 rounded-full bg-primary-500 mr-2"></span>
                {{ industry.name }}
              </div>
              <h3 class="text-2xl font-bold text-white mb-2 group-hover:text-primary-400 transition-colors">{{ industry.name }}</h3>
              <p class="text-gray-300 line-clamp-2 opacity-0 group-hover:opacity-100 transition-opacity duration-300 delay-100">
                {{ industry.desc }}
              </p>
              
              <div class="mt-4 flex items-center text-primary-400 font-medium text-sm opacity-0 group-hover:opacity-100 transition-opacity duration-300 delay-200">
                查看案例 <ArrowRight class="ml-2 w-4 h-4" />
              </div>
            </div>
          </router-link>
        </div>
      </div>
    </section>

    <!-- News Preview (Minimalist) -->
    <!-- Removed as per request -->
  </div>
</template>

<style scoped>
/* Ken Burns Effect */
@keyframes ken-burns {
  0% { transform: scale(1); }
  100% { transform: scale(1.1); }
}
.animate-ken-burns {
  animation: ken-burns 10s ease-out infinite alternate;
}

/* Slide Background Animation */
@keyframes slide-bg {
  0% { background-position: 0 0; }
  100% { background-position: 100px 100px; }
}
.animate-slide-bg {
  animation: slide-bg 20s linear infinite;
}

:deep(.swiper-pagination-bullet) {
  background: white;
  opacity: 0.3;
  width: 12px;
  height: 12px;
  transition: all 0.3s;
}

:deep(.swiper-pagination-bullet-active) {
  background: var(--color-primary-500);
  opacity: 1;
  width: 30px;
  border-radius: 6px;
}

:deep(.swiper-button-next),
:deep(.swiper-button-prev) {
  color: white;
  background: rgba(255,255,255,0.1);
  width: 50px;
  height: 50px;
  border-radius: 50%;
  backdrop-filter: blur(4px);
  transition: all 0.3s;
}

:deep(.swiper-button-next:after),
:deep(.swiper-button-prev:after) {
  font-size: 20px;
}

:deep(.swiper-button-next:hover),
:deep(.swiper-button-prev:hover) {
  background: var(--color-primary-600);
}
</style>