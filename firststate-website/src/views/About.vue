<script setup>
import { Award, FileCode, HardHat, Lightbulb, Lock, ShieldCheck } from 'lucide-vue-next';
import siteData from '../data/site_data.json';
import HonorWall from './about/HonorWall.vue';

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

const about = siteData.about

// Map icon string names to components
const iconMap = {
  Award, ShieldCheck, Lock, HardHat, FileCode, Lightbulb
}
</script>

<template>
  <div class="bg-bg-primary min-h-screen">
    <div class="bg-primary-900 text-white py-20">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <h1 class="text-4xl font-bold mb-4 text-white">关于我们</h1>
        <p class="text-xl text-gray-300 max-w-2xl mx-auto">
          致力于成为全球领先的工业互联网与人工智能解决方案提供商
        </p>
      </div>
    </div>

    <!-- Intro -->
    <div id="intro" class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
      <div class="flex flex-col lg:flex-row gap-16 items-center">
        <!-- Image Side -->
        <div class="lg:w-1/2 relative h-96 lg:h-[600px] rounded-3xl overflow-hidden shadow-2xl group">
          <div class="absolute inset-0 bg-gradient-to-tr from-primary-900/40 to-transparent z-10"></div>
          <img 
            src="https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?q=80&w=2070&auto=format&fit=crop" 
            alt="Company Building" 
            class="w-full h-full object-cover transform transition-transform duration-700 group-hover:scale-105"
          />
          <!-- Experience Badge -->
        </div>
        
        <!-- Text Side -->
        <div class="w-full lg:w-1/2">
          <div class="flex items-center mb-6">
            <div class="w-12 h-1 bg-primary-500 mr-4"></div>
            <span class="text-primary-600 font-bold tracking-widest uppercase">About Us</span>
          </div>
          <h2 class="text-3xl lg:text-4xl font-bold text-text-primary mb-8">
            关于 <span class="text-primary-600">首域</span>科技
          </h2>
          <div class="text-lg text-text-secondary leading-loose text-justify space-y-6">
            <p>
              首域科技是一家以<span class="font-bold text-primary-600">“智能+”</span>为核心，深耕于“新基建”时代“互联网制造、工业互联”领域，依托工业大数据和人工智能技术助力传统制造业转型升级的高科技企业。
            </p>
            <p>
              公司核心管理人员均来自于世界500强及阿里等互联网巨头，并拥有一名<span class="font-bold text-primary-600">国家级海外高层次人才引进专家</span>成员。核心技术团队汇聚了国内外顶尖高校、科研机构博士、硕士人才，博士占比50%以上。
            </p>
            <p>
              我们的愿景是成为国内领先的可信赖工业互联网平台、系统集成、智慧城市提供商。业务涵盖：大数据挖掘及决策支持、工业、通信、电力、交通、医疗等10+重点行业与解决方案。
            </p>
          </div>
        </div>
      </div>
    </div>

    <!-- Culture (New Section) -->
    <div class="bg-white dark:bg-gray-900 py-24 overflow-hidden">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <h2 class="text-3xl font-bold text-text-primary mb-2 uppercase">Our Culture</h2>
        <p class="text-xl text-text-secondary mb-16 font-light">我们的文化</p>
        
        <div class="flex flex-wrap justify-center gap-8 md:gap-16 relative">
          <!-- Decorative Line -->
          <div class="absolute top-1/2 left-0 w-full h-[1px] bg-gray-200 dark:bg-gray-800 -z-10 hidden md:block"></div>
          
          <div v-for="(item, index) in about.culture" :key="index" class="relative group">
            <div 
              class="w-32 h-32 md:w-40 md:h-40 rounded-full flex flex-col items-center justify-center text-white shadow-lg transition-transform duration-300 hover:scale-110 z-10 relative"
              :class="item.color || 'bg-primary-500'"
            >
              <span class="text-xs md:text-sm uppercase tracking-wider opacity-80 mb-1">{{ item.en }}</span>
              <span class="text-xl md:text-2xl font-bold">{{ item.name }}</span>
            </div>
            <!-- Ripple Effect -->
            <div class="absolute inset-0 rounded-full animate-ping opacity-20" :class="item.color || 'bg-primary-500'"></div>
          </div>
        </div>
      </div>
    </div>

    <!-- Vision (New Section) -->
    <div class="relative py-24 bg-bg-secondary">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex flex-col lg:flex-row-reverse gap-16 items-center">
          <!-- Image Side -->
          <div class="w-full lg:w-1/2 relative">
             <div class="absolute -top-10 -right-10 w-32 h-32 bg-primary-200 dark:bg-primary-900/30 rounded-full blur-2xl"></div>
             <img 
               :src="about.vision.image" 
               alt="Company Vision" 
               class="w-full rounded-tr-[80px] rounded-bl-[80px] shadow-2xl relative z-10"
             />
          </div>
          
          <!-- Text Side -->
          <div class="w-full lg:w-1/2">
            <h2 class="text-3xl lg:text-4xl font-bold text-text-primary mb-4">{{ about.vision.title }}</h2>
            <p class="text-xl text-primary-600 font-medium mb-8">{{ about.vision.subtitle }}</p>
            
            <div class="bg-white dark:bg-gray-800 p-8 rounded-2xl shadow-sm border-l-4 border-primary-500">
              <p class="text-text-secondary text-lg leading-relaxed">
                {{ about.vision.desc }}
              </p>
            </div>
            
            <div class="mt-8 flex items-center text-primary-600 cursor-pointer group">
              <span class="font-bold mr-2">了解更多企业战略</span>
              <div class="w-8 h-8 rounded-full bg-primary-100 dark:bg-primary-900/50 flex items-center justify-center group-hover:translate-x-2 transition-transform">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 5l7 7m0 0l-7 7m7-7H3" />
                </svg>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- History Timeline (Vertical Centered) -->
    <div id="history" class="bg-bg-secondary py-24">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h2 class="text-3xl font-bold text-text-primary mb-16 text-center">发展历程</h2>
        
        <div class="relative">
          <!-- Center Vertical Line -->
          <div class="absolute left-1/2 transform -translate-x-1/2 h-full w-0.5 bg-gray-200 dark:bg-gray-700"></div>

          <div class="space-y-16">
            <div v-for="(item, index) in about.history" :key="index" class="relative flex items-center justify-between group w-full">
              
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

    <!-- Team -->
    <div id="team" class="bg-gray-50 dark:bg-slate-900 py-24">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="text-center mb-16">
          <h2 class="text-3xl font-bold text-primary-600 mb-2 uppercase tracking-wider">Our Team</h2>
          <p class="text-xl text-gray-600 dark:text-gray-300">我们的团队</p>
        </div>
        
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          <div v-for="member in about.team" :key="member.id" class="bg-white dark:bg-gray-800 rounded-2xl p-8 shadow-lg hover:shadow-xl transition-all duration-300 group">
            <div class="flex items-center mb-6">
              <div class="w-20 h-20 rounded-full overflow-hidden mr-4 border-2 border-primary-100 dark:border-primary-900">
                <img :src="resolvePath(member.image)" :alt="member.name" class="w-full h-full object-cover transform group-hover:scale-110 transition-transform duration-500" />
              </div>
              <div>
                <h3 class="text-xl font-bold text-gray-900 dark:text-white">{{ member.name }}</h3>
                <p class="text-primary-600 font-medium text-sm">{{ member.title }}</p>
              </div>
            </div>
            <p class="text-gray-600 dark:text-gray-400 text-sm leading-relaxed text-justify">
              {{ member.desc }}
            </p>
          </div>
        </div>
      </div>
    </div>

    <!-- Partners -->
    <div id="partners" class="py-24 bg-white dark:bg-gray-900">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <h2 class="text-3xl font-bold text-gray-900 dark:text-white mb-2">合作伙伴</h2>
        <p class="text-gray-500 mb-12">全球战略合作伙伴</p>
        
        <div class="grid grid-cols-2 md:grid-cols-4 gap-8">
          <div v-for="partner in about.partners" :key="partner.id" class="flex items-center justify-center p-4 bg-white dark:bg-gray-800 rounded-xl hover:shadow-lg transition-all duration-300 group h-32 border border-gray-100 dark:border-gray-700 overflow-hidden">
            <img 
              :src="resolvePath(partner.logo)" 
              :alt="partner.name" 
              class="w-full h-full object-contain transition-transform duration-300 group-hover:scale-105"
            />
          </div>
        </div>
      </div>
    </div>

    <!-- Core Certifications (Highlights) -->
    <div id="honors" class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
      <h2 class="text-3xl font-bold text-text-primary mb-4 text-center">核心资质</h2>
      <p class="text-text-secondary text-center mb-16 max-w-2xl mx-auto">多项国家级认证与行业专利，见证首域科技的技术实力与创新成果。</p>
      
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
        <div v-for="(honor, index) in about.honors" :key="index" class="bg-white rounded-2xl p-10 shadow-lg flex flex-col items-center justify-center text-center hover:shadow-xl transition-all duration-300 hover:-translate-y-1 min-h-[260px] group">
          <div class="w-20 h-20 rounded-full flex items-center justify-center mb-8 transition-transform group-hover:scale-110" :class="honor.bg || 'bg-primary-50'">
            <component :is="iconMap[honor.icon] || Award" class="w-10 h-10" :class="honor.color || 'text-primary-500'" />
          </div>
          <h3 class="text-xl font-bold text-gray-900 mb-3">{{ honor.title }}</h3>
          <p class="text-gray-500 text-sm">{{ honor.subtitle }}</p>
        </div>
      </div>
    </div>

    <!-- Honor Wall (Waterfall) -->
    <HonorWall />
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