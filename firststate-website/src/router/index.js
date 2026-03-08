import { createRouter, createWebHistory } from 'vue-router'
import Home from '../views/Home.vue'
import Products from '../views/Products.vue'
import ProductSolution from '../views/ProductSolution.vue'
import About from '../views/About.vue'
import AboutIntro from '../views/about/Intro.vue'
import AboutHistory from '../views/about/History.vue'
import AboutHonors from '../views/about/Honors.vue'
import News from '../views/News.vue'
import Contact from '../views/Contact.vue'
import IndustryDetail from '../views/IndustryDetail.vue'

const routes = [
  { path: '/', name: 'Home', component: Home },
  { path: '/products', name: 'Products', component: Products },
  { path: '/products/:id', name: 'ProductDetail', component: ProductSolution },
  { path: '/industries/:id', name: 'IndustryDetail', component: IndustryDetail },
  { path: '/about', name: 'About', component: About },
  { path: '/about/intro', name: 'AboutIntro', component: AboutIntro },
  { path: '/about/history', name: 'AboutHistory', component: AboutHistory },
  { path: '/about/honors', name: 'AboutHonors', component: AboutHonors },
  { path: '/news', name: 'News', component: News },
  { path: '/contact', name: 'Contact', component: Contact },
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) {
      return savedPosition
    }
    if (to.hash) {
      return {
        el: to.hash,
        behavior: 'smooth',
      }
    }
    return { top: 0 }
  },
})

export default router
