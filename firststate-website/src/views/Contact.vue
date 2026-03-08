<script setup>
import { LMap, LMarker, LPopup, LTileLayer } from "@vue-leaflet/vue-leaflet";
import "leaflet/dist/leaflet.css";
import { Mail, MapPin, Phone, Send } from 'lucide-vue-next';
import { ref } from 'vue';
import siteData from '../data/site_data.json';

const company = siteData.company

// Coordinates for Linping Chamber of Commerce Building, Hangzhou (approximate)
// 30.428585, 120.301323
const zoom = ref(15);
const center = [30.428585, 120.301323];
const markerLatLng = [30.428585, 120.301323];
</script>

<template>
  <div class="bg-bg-primary min-h-screen">
    <div class="bg-primary-900 text-white py-20">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <h1 class="text-4xl font-bold mb-4 text-white">联系我们</h1>
        <p class="text-xl text-gray-300 max-w-2xl mx-auto">
          如果您有任何需求或疑问，欢迎随时与我们联系
        </p>
      </div>
    </div>

    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-16">
        <!-- Contact Info -->
        <div>
          <h2 class="text-3xl font-bold text-text-primary mb-8">联系方式</h2>
          <div class="space-y-8">
            <div class="flex items-start p-6 bg-bg-secondary rounded-xl">
              <MapPin class="w-8 h-8 text-primary-500 mr-6 flex-shrink-0" />
              <div>
                <h3 class="text-lg font-bold text-text-primary mb-2">公司地址</h3>
                <p class="text-text-secondary">{{ company.address }}</p>
              </div>
            </div>
            
            <div class="flex items-start p-6 bg-bg-secondary rounded-xl">
              <Phone class="w-8 h-8 text-primary-500 mr-6 flex-shrink-0" />
              <div>
                <h3 class="text-lg font-bold text-text-primary mb-2">电话 / 传真</h3>
                <p class="text-text-secondary">{{ company.phone }}</p>
              </div>
            </div>
            
            <div class="flex items-start p-6 bg-bg-secondary rounded-xl">
              <Mail class="w-8 h-8 text-primary-500 mr-6 flex-shrink-0" />
              <div>
                <h3 class="text-lg font-bold text-text-primary mb-2">电子邮箱</h3>
                <p class="text-text-secondary">{{ company.email }}</p>
              </div>
            </div>
          </div>

          <!-- Map Component -->
          <div class="mt-12 h-80 rounded-2xl overflow-hidden shadow-md z-0 relative">
            <l-map ref="map" v-model:zoom="zoom" :center="center" :use-global-leaflet="false">
              <l-tile-layer
                url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                layer-type="base"
                name="OpenStreetMap"
              ></l-tile-layer>
              <l-marker :lat-lng="markerLatLng">
                <l-popup>
                  <div class="text-center">
                    <h3 class="font-bold text-primary-600 mb-1">首域科技</h3>
                    <p class="text-xs text-gray-600">{{ company.address }}</p>
                  </div>
                </l-popup>
              </l-marker>
            </l-map>
          </div>
        </div>

        <!-- Contact Form -->
        <div class="bg-bg-secondary p-8 md:p-12 rounded-3xl shadow-sm">
          <h2 class="text-2xl font-bold text-text-primary mb-6">在线留言</h2>
          <form class="space-y-6">
            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div>
                <label class="block text-sm font-medium text-text-secondary mb-2">姓名</label>
                <input type="text" class="w-full px-4 py-3 rounded-lg bg-bg-primary text-text-primary focus:ring-2 focus:ring-primary-500 focus:outline-none transition-all shadow-sm" placeholder="您的姓名">
              </div>
              <div>
                <label class="block text-sm font-medium text-text-secondary mb-2">电话</label>
                <input type="tel" class="w-full px-4 py-3 rounded-lg bg-bg-primary text-text-primary focus:ring-2 focus:ring-primary-500 focus:outline-none transition-all shadow-sm" placeholder="联系电话">
              </div>
            </div>
            
            <div>
              <label class="block text-sm font-medium text-text-secondary mb-2">邮箱</label>
              <input type="email" class="w-full px-4 py-3 rounded-lg bg-bg-primary text-text-primary focus:ring-2 focus:ring-primary-500 focus:outline-none transition-all shadow-sm" placeholder="your@email.com">
            </div>

            <div>
              <label class="block text-sm font-medium text-text-secondary mb-2">需求描述</label>
              <textarea rows="4" class="w-full px-4 py-3 rounded-lg bg-bg-primary text-text-primary focus:ring-2 focus:ring-primary-500 focus:outline-none transition-all shadow-sm" placeholder="请简要描述您的需求..."></textarea>
            </div>

            <button type="submit" class="w-full py-4 bg-primary-600 hover:bg-primary-700 text-white font-bold rounded-lg transition-all shadow-lg hover:shadow-primary-600/30 flex items-center justify-center transform hover:-translate-y-0.5">
              <Send class="w-5 h-5 mr-2" />
              发送留言
            </button>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>
