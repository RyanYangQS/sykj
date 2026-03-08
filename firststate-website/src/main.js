import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import router from './router'
import { MotionPlugin } from '@vueuse/motion'

const app = createApp(App)

// Global error handler to debug blank page issues
app.config.errorHandler = (err, instance, info) => {
  console.error('Global Error:', err)
  console.error('Vue Instance:', instance)
  console.error('Error Info:', info)
  
  // Display error on screen for easier debugging
  const errorDiv = document.createElement('div')
  errorDiv.style.position = 'fixed'
  errorDiv.style.top = '0'
  errorDiv.style.left = '0'
  errorDiv.style.width = '100%'
  errorDiv.style.backgroundColor = '#fee2e2'
  errorDiv.style.color = '#991b1b'
  errorDiv.style.padding = '20px'
  errorDiv.style.zIndex = '99999'
  errorDiv.style.fontFamily = 'monospace'
  errorDiv.style.whiteSpace = 'pre-wrap'
  errorDiv.innerHTML = `<strong>Application Error:</strong><br>${err.message}<br><br>${err.stack}`
  document.body.appendChild(errorDiv)
}

app.use(router)
app.use(MotionPlugin)

app.mount('#app')
