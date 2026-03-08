<script setup>
import { ref, nextTick, watch } from 'vue'
import { MessageCircle, X, Send, Bot, User } from 'lucide-vue-next'

const isOpen = ref(false)
const inputValue = ref('')
const messagesContainer = ref(null)
const isTyping = ref(false)

// Initial mock messages
const messages = ref([
  { 
    id: 1, 
    text: '您好！我是首域科技智能助手。', 
    isUser: false, 
    time: new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'}) 
  },
  { 
    id: 2, 
    text: '请问有什么可以帮您？您可以询问关于“智联孪生”、“工业互联网”或“联系方式”等问题。', 
    isUser: false, 
    time: new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'}) 
  }
])

const toggleChat = () => {
  isOpen.value = !isOpen.value
  if (isOpen.value) {
    scrollToBottom()
  }
}

const scrollToBottom = async () => {
  await nextTick()
  if (messagesContainer.value) {
    messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
  }
}

const sendMessage = async () => {
  if (!inputValue.value.trim()) return
  
  const userText = inputValue.value
  
  // Add user message
  messages.value.push({
    id: Date.now(),
    text: userText,
    isUser: true,
    time: new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})
  })
  
  inputValue.value = ''
  await scrollToBottom()
  
  // Simulate bot thinking
  isTyping.value = true
  
  setTimeout(async () => {
    isTyping.value = false
    let replyText = '收到您的消息，我们的专业顾问会尽快为您解答。您也可以直接拨打 0571-88772507 进行咨询。'
    
    // Simple keyword matching for mock responses
    if (userText.includes('智联孪生') || userText.includes('数字孪生') || userText.includes('Twin')) {
      replyText = '首域科技“智联孪生”平台基于 SageLink 工业智能平台，构建高保真数字孪生体，支持多物理场仿真与实时数据驱动。您可以访问“产品及解决方案”页面查看详情。'
    } else if (userText.includes('智联传感') || userText.includes('传感器')) {
      replyText = '“智联传感”是我们新一代工业物联网传感解决方案，具备微秒级数据采集与边缘智能分析能力。'
    } else if (userText.includes('招聘') || userText.includes('工作') || userText.includes('加入')) {
      replyText = '我们正在寻找优秀的工业互联网人才！请将您的简历发送至 hr@firststate.com.cn。'
    } else if (userText.includes('地址') || userText.includes('在哪')) {
      replyText = '公司地址：浙江省杭州市临平区临平商会大厦B座5楼。欢迎莅临指导！'
    } else if (userText.includes('你好') || userText.includes('hello')) {
      replyText = '您好！很高兴为您服务。'
    }
    
    messages.value.push({
      id: Date.now() + 1,
      text: replyText,
      isUser: false,
      time: new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})
    })
    await scrollToBottom()
  }, 1500)
}
</script>

<template>
  <div class="fixed bottom-8 right-8 z-50 flex flex-col items-end pointer-events-none">
    
    <!-- Chat Window -->
    <transition
      enter-active-class="transition duration-300 ease-out transform"
      enter-from-class="opacity-0 translate-y-10 scale-95"
      enter-to-class="opacity-100 translate-y-0 scale-100"
      leave-active-class="transition duration-200 ease-in transform"
      leave-from-class="opacity-100 translate-y-0 scale-100"
      leave-to-class="opacity-0 translate-y-10 scale-95"
    >
      <div v-if="isOpen" class="mb-4 w-[350px] md:w-[380px] bg-white dark:bg-gray-900 rounded-2xl shadow-2xl overflow-hidden border border-gray-100 dark:border-gray-800 pointer-events-auto flex flex-col max-h-[600px]">
        
        <!-- Header -->
        <div class="bg-primary-600 p-4 flex items-center justify-between text-white shadow-md">
          <div class="flex items-center space-x-3">
            <div class="w-10 h-10 bg-white/20 rounded-full flex items-center justify-center backdrop-blur-sm">
              <Bot class="w-6 h-6 text-white" />
            </div>
            <div>
              <h3 class="font-bold text-lg leading-none">智能客服助手</h3>
              <p class="text-xs text-primary-100 mt-1 flex items-center">
                <span class="w-2 h-2 bg-green-400 rounded-full mr-1 animate-pulse"></span>
                在线中
              </p>
            </div>
          </div>
          <button @click="toggleChat" class="text-white/80 hover:text-white transition-colors p-1 hover:bg-white/10 rounded-lg">
            <X class="w-5 h-5" />
          </button>
        </div>
        
        <!-- Messages Area -->
        <div class="flex-1 bg-gray-50 dark:bg-gray-950 p-4 overflow-y-auto min-h-[300px] max-h-[400px]" ref="messagesContainer">
          <div class="space-y-4">
            <div v-for="msg in messages" :key="msg.id" class="flex items-end gap-2" :class="msg.isUser ? 'flex-row-reverse' : 'flex-row'">
              
              <!-- Avatar -->
              <div class="w-8 h-8 rounded-full flex-shrink-0 flex items-center justify-center shadow-sm"
                   :class="msg.isUser ? 'bg-primary-100 dark:bg-primary-900/30' : 'bg-white dark:bg-gray-800'">
                <User v-if="msg.isUser" class="w-5 h-5 text-primary-600" />
                <Bot v-else class="w-5 h-5 text-primary-600" />
              </div>
              
              <!-- Bubble -->
              <div class="max-w-[80%] space-y-1">
                <div class="px-4 py-2.5 rounded-2xl shadow-sm text-sm leading-relaxed"
                     :class="msg.isUser ? 'bg-primary-600 text-white rounded-br-none' : 'bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-200 rounded-bl-none border border-gray-100 dark:border-gray-700'">
                  {{ msg.text }}
                </div>
                <div class="text-[10px] text-gray-400 px-1" :class="msg.isUser ? 'text-right' : 'text-left'">
                  {{ msg.time }}
                </div>
              </div>
            </div>
            
            <!-- Typing Indicator -->
            <div v-if="isTyping" class="flex items-end gap-2">
               <div class="w-8 h-8 rounded-full bg-white dark:bg-gray-800 flex-shrink-0 flex items-center justify-center shadow-sm border border-gray-100 dark:border-gray-700">
                <Bot class="w-5 h-5 text-primary-600" />
              </div>
              <div class="bg-white dark:bg-gray-800 px-4 py-3 rounded-2xl rounded-bl-none shadow-sm border border-gray-100 dark:border-gray-700">
                <div class="flex space-x-1">
                  <div class="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style="animation-delay: 0ms"></div>
                  <div class="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style="animation-delay: 150ms"></div>
                  <div class="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style="animation-delay: 300ms"></div>
                </div>
              </div>
            </div>
          </div>
        </div>
        
        <!-- Input Area -->
        <div class="bg-white dark:bg-gray-900 p-3 border-t border-gray-100 dark:border-gray-800">
          <form @submit.prevent="sendMessage" class="relative flex items-center gap-2">
            <input 
              v-model="inputValue" 
              type="text" 
              placeholder="请输入您的问题..." 
              class="flex-1 bg-gray-100 dark:bg-gray-800 text-gray-900 dark:text-white rounded-full px-4 py-3 text-sm focus:outline-none focus:ring-2 focus:ring-primary-500/50 transition-all placeholder-gray-400"
            />
            <button 
              type="submit" 
              :disabled="!inputValue.trim()"
              class="w-10 h-10 rounded-full bg-primary-600 text-white flex items-center justify-center hover:bg-primary-700 active:scale-95 transition-all disabled:opacity-50 disabled:cursor-not-allowed shadow-md"
            >
              <Send class="w-4 h-4 ml-0.5" />
            </button>
          </form>
          <div class="text-center mt-2">
            <p class="text-[10px] text-gray-400">Powered by SageLink AI</p>
          </div>
        </div>
      </div>
    </transition>

    <!-- Toggle Button -->
    <button 
      @click="toggleChat"
      class="w-14 h-14 bg-primary-600 hover:bg-primary-700 text-white rounded-full shadow-lg hover:shadow-xl transition-all duration-300 flex items-center justify-center group pointer-events-auto relative"
      :class="{ 'rotate-90': isOpen }"
    >
      <span v-if="!isOpen" class="absolute top-0 right-0 w-3 h-3 bg-red-500 rounded-full border-2 border-white dark:border-gray-900 z-10 animate-pulse"></span>
      <MessageCircle v-if="!isOpen" class="w-7 h-7 group-hover:scale-110 transition-transform" />
      <X v-else class="w-7 h-7 rotate-90 group-hover:scale-110 transition-transform" />
    </button>
  </div>
</template>

<style scoped>
/* Custom Scrollbar */
div::-webkit-scrollbar {
  width: 6px;
}
div::-webkit-scrollbar-track {
  background: transparent;
}
div::-webkit-scrollbar-thumb {
  background-color: rgba(156, 163, 175, 0.3);
  border-radius: 3px;
}
div::-webkit-scrollbar-thumb:hover {
  background-color: rgba(156, 163, 175, 0.5);
}
</style>