<script setup>
import { RouterLink, RouterView } from 'vue-router'
import Navbar from './components/Navbar.vue'
import Footer from './components/Footer.vue'
import ChatWidget from './components/ChatWidget.vue'
</script>

<template>
  <div class="flex flex-col min-h-screen bg-gray-50 text-slate-800 font-sans">
    <Navbar />
    <main class="flex-grow pt-16">
      <RouterView />
    </main>
    <Footer />
    <ChatWidget />
  </div>
</template>

<style>
/* Global styles if needed */
</style>
