# 首域科技 (First State Technology) 官网

基于 **Vue 3** + **Vite** + **Tailwind CSS** 构建的现代化企业级响应式官网。

## 🛠 技术栈

- **框架**: Vue 3.5 (Composition API, Script Setup)
- **构建**: Vite 5
- **样式**: Tailwind CSS 3.4 (Dark Mode, Responsive)
- **可视化**: ECharts 5 (3D Scatter, Radar, Graph)
- **动画**: @vueuse/motion, CSS Keyframes
- **组件**: Swiper.js, Lucide Icons

## ✨ 核心亮点

1.  **3D 数字孪生可视化**: 
    - 使用 ECharts 3D Scatter + 斐波那契球体算法模拟 3D 旋转点云。
    - 通过 `shallowRef` 和手动帧更新优化性能，实现流畅动画。
2.  **全站响应式 & 深色模式**: 
    - Mobile-First 设计，适配全终端。
    - 完美支持系统级深色模式切换。
3.  **数据驱动架构**: 
    - 内容与视图分离，通过 `site_data.json` 动态渲染页面。
4.  **智能交互体验**: 
    - 集成全局悬浮智能客服组件，支持模拟 AI 对话。
    - 页面元素具备入场动画与交互反馈。

## 🚀 快速开始

```bash
# 安装依赖
npm install

# 启动开发服务器
npm run dev

# 构建生产环境
npm run build
```

## 📂 目录结构

```
src/
├── components/   # 公共组件 (Navbar, Footer, ChatWidget)
├── views/        # 页面视图 (Home, About, Products...)
├── data/         # 静态数据源 (site_data.json)
└── assets/       # 静态资源
```
