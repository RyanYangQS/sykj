<script setup>
import { Calendar } from 'lucide-vue-next';
import siteData from '../data/site_data.json';

const news = siteData.news
</script>

<template>
  <div class="bg-bg-primary min-h-screen">
    <div class="bg-primary-900 text-white py-20">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h1 class="text-4xl font-bold mb-4 text-white">新闻动态</h1>
        <p class="text-xl text-gray-300">
          了解首域科技的最新进展与行业资讯
        </p>
      </div>
    </div>

    <div class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
      <div class="space-y-8">
        <article v-for="item in news" :key="item.id" class="flex flex-col md:flex-row gap-8 bg-bg-secondary p-8 rounded-3xl shadow-sm hover:shadow-lg transition-all duration-300 transform hover:-translate-y-1">
          <div class="md:w-1/3">
            <div class="bg-primary-100 dark:bg-primary-900 w-full h-48 rounded-xl flex items-center justify-center">
               <span class="text-primary-500 font-bold">新闻图片</span>
            </div>
          </div>
          <div class="md:w-2/3 flex flex-col justify-center">
            <div class="flex items-center text-sm text-text-secondary mb-3">
              <Calendar class="w-4 h-4 mr-2" />
              {{ item.date }}
            </div>
            <h2 class="text-2xl font-bold text-text-primary mb-4 hover:text-primary-600 transition-colors cursor-pointer">
              {{ item.title }}
            </h2>
            <p class="text-text-secondary leading-relaxed mb-6">
              {{ item.summary }}
            </p>
            <button class="self-start text-primary-600 font-medium hover:text-primary-700 hover:underline">
              阅读全文
            </button>
          </div>
        </article>
      </div>
    </div>
  </div>
</template>
