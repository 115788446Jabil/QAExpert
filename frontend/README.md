# 工厂缺陷图文检索系统前端

这是一个基于Vue 3和Element Plus的现代化前端应用，用于工厂缺陷的图文检索和分析。

## 功能特性

- 🏠 **首页**: 系统介绍和功能概览
- 🔍 **搜索页面**: 支持文本搜索和图像搜索缺陷案例
- 📋 **缺陷案例管理**: 添加、查看和管理缺陷案例

## 技术栈

- **Vue 3**: 渐进式JavaScript框架
- **Element Plus**: Vue 3的组件库
- **Vue Router**: 官方路由管理器
- **Axios**: HTTP客户端
- **Vite**: 快速构建工具
- **TypeScript**: 类型安全的JavaScript

## 界面设计特点

- 🎨 **现代化设计**: 使用渐变色和卡片式布局
- 📱 **响应式设计**: 适配桌面和移动设备
- ⚡ **流畅动画**: 悬停效果和过渡动画
- 🎯 **用户友好**: 简洁直观的操作界面

## 安装和运行

1. 安装依赖：
```bash
npm install
```

2. 启动开发服务器：
```bash
npm run dev
```

3. 构建生产版本：
```bash
npm run build
```

## 项目结构

```
frontend/
├── src/
│   ├── views/          # 页面组件
│   │   ├── HomePage.vue
│   │   ├── SearchPage.vue
│   │   └── CasesPage.vue
│   ├── router/         # 路由配置
│   ├── App.vue         # 根组件
│   ├── main.ts         # 应用入口
│   └── style.css       # 全局样式
├── index.html          # HTML模板
└── package.json        # 项目配置
```