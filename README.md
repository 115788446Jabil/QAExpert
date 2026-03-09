# QAExpert - 工厂缺陷图文检索系统

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.8+-green)
![Vue](https://img.shields.io/badge/vue-3.x-yellow)
![License](https://img.shields.io/badge/license-MIT-blue)

## 📋 项目简介

QAExpert 是一个基于多模态 AI 技术的工厂缺陷图文检索系统，支持通过文本描述或上传图片来查找类似的缺陷案例。该系统集成了 CLIP 图像编码、LLM 智能对话和语义重排等先进技术，能够快速准确地匹配和推荐相关的缺陷案例。

## ✨ 核心功能

- 🔍 **文本搜索**: 输入缺陷描述关键词，系统会自动检索相似的缺陷案例
- 🖼️ **图像搜索**: 上传缺陷图片，通过视觉识别查找相似案例
- 💬 **智能对话**: 与系统进行自然语言交互，获取更深入的分析和解答
- 📊 **结果重排**: 使用 BGE Reranker 模型对搜索结果进行精排优化
- 🎯 **快速检索**: 基于 ChromaDB 向量数据库实现毫秒级响应

## 🏗️ 系统架构

```
┌─────────────────────────────────────────────┐
│           Frontend (Vue 3 + Vite)            │
│  - HomePage.vue      - 首页概览              │
│  - SearchPage.vue    - 图文搜索页面          │
│  - CasesPage.vue     - 案例管理页面          │
└─────────────────────────────────────────────┘
                    ↓ HTTP/Axios
┌─────────────────────────────────────────────┐
│           Backend (FastAPI)                  │
│  - /api/search      - 文本搜索接口           │
│  - /api/image       - 图像搜索接口           │
│  - /api/list        - 案例列表接口           │
│  - /api/chat        - 智能对话接口           │
└─────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────┐
│         Vector Database (ChromaDB)           │
│         Data Files (Pickle/JSON)             │
└─────────────────────────────────────────────┘
```

## 📦 技术栈

### 前端技术

| 技术 | 版本 | 说明 |
|------|------|------|
| Vue 3 | ^3.3.4 | 渐进式 JavaScript 框架 |
| Element Plus | ^2.3.5 | UI 组件库 |
| Vue Router | ^4.2.5 | 官方路由管理器 |
| Axios | ^1.6.0 | HTTP 客户端 |
| Vite | ^5.0.0 | 构建工具 |
| TypeScript | ^5.3.0 | 类型安全 |

### 后端技术

| 技术 | 版本 | 说明 |
|------|------|------|
| Python | >=3.8 | 编程语言 |
| FastAPI | ^0.104.1 | Web 框架 |
| PyTorch | ^2.0.0 | 深度学习框架 |
| sentence-transformers | ^2.2.2 | CLIP 模型封装 |
| ChromaDB | ^0.4.24 | 向量数据库 |
| transformers | ^4.35.2 | LLM 运行 |
| accelerate | ^0.24.1 | GPU 加速 |

### AI 模型

| 模型 | 用途 | 配置 |
|------|------|------|
| CLIP | 图像编码 | openai/clip-vit-base-patch32 |
| BGE Reranker | 结果重排 | BAAI/bge-reranker-v2-m3 |
| Qwen-3.5 | LLM 对话 | qwen3.5:9b (4bit 量化) |

## 🚀 快速开始

### 环境要求

- Python >= 3.8
- Node.js >= 16
- GPU (可选，建议 NVIDIA CUDA 11.8+)

### 后端设置

```bash
# 进入后端目录
cd backend

# 创建虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑.env 文件配置模型路径和 API 密钥

# 启动后端服务
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 前端设置

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev

# 构建生产版本
npm run build
```

### API 端点

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/search | 文本搜索缺陷案例 |
| POST | /api/image | 图像搜索缺陷案例 |
| GET | /api/list | 获取案例列表 |
| GET | /api/{case_id} | 获取案例详情 |
| POST | /api/chat | 与系统聊天对话 |

#### 搜索示例请求

```bash
# 文本搜索
curl "http://localhost:8000/api/search?query=螺丝滑丝&top_k=5"

# 图像搜索
curl -X POST -F "image=@defect.jpg" http://localhost:8000/api/image
```

## 📁 项目结构

```
QAExpert/
├── backend/                 # 后端服务
│   ├── app/
│   │   ├── api/            # API 路由
│   │   │   └── cases.py    # 案例相关接口
│   │   ├── database/       # 数据库管理
│   │   │   ├── chroma_db.py
│   │   │   └── data_manager.py
│   │   ├── models/         # AI 模型模块
│   │   │   ├── embedding.py   # CLIP 嵌入模型
│   │   │   ├── llm.py         # LLM 模型
│   │   │   └── reranker.py    # 重排模型
│   │   ├── utils/          # 工具函数
│   │   └── main.py         # FastAPI 应用入口
│   ├── config.py           # 配置文件
│   └── requirements.txt    # Python 依赖
├── frontend/               # 前端应用
│   ├── src/
│   │   ├── views/         # 页面组件
│   │   ├── router/        # 路由配置
│   │   ├── App.vue        # 根组件
│   │   └── main.ts        # 应用入口
│   ├── index.html
│   └── package.json
├── data/                   # 数据文件
│   ├── cases/             # 案例图片
│   └── images/            # 图像数据
├── vector_db/             # 向量数据库持久化
└── README.md              # 项目说明文档
```

## 🔧 配置说明

### 后端配置 (backend/config.py)

```python
MODEL_CONFIG = {
    "clip_model": "openai/clip-vit-base-patch32",      # CLIP 模型路径
    "reranker_model": "BAAI/bge-reranker-v2-m3",        # 重排模型
    "llm_model": "qwen3.5:9b",                          # LLM 模型
}

VECTOR_DB_CONFIG = {
    "persist_directory": "./vector_db",                  # 向量库路径
    "collection_name": "defect_cases",                   # 集合名称
    "embedding_dim": 512,                                # 嵌入维度
}

API_CONFIG = {
    "host": "0.0.0.0",                                   # API 主机
    "port": 8000,                                        # API 端口
}
```

### 前端配置 (frontend/vite.config.js)

可自定义主题色、API 地址等：

```javascript
export default defineConfig({
  base: './',
  server: {
    port: 3000,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true
      }
    }
  }
})
```

## 📝 API 接口文档

### 1. 文本搜索 (GET /api/search)

查询与描述匹配的缺陷案例。

**参数:**
- `query` (string, required): 搜索关键词
- `top_k` (int, optional, default=10): 返回结果数量

**响应示例:**
```json
{
  "results": [
    {
      "image": "./data/cases/defect_0.jpg",
      "caption": "...",
      "tags": ["..."],
      "score": 0.95
    }
  ]
}
```

### 2. 图像搜索 (POST /api/image)

上传缺陷图片进行视觉相似度搜索。

**参数:**
- `image` (file, required): 上传的缺陷图片文件

**响应示例:**
```json
{
  "results": [
    {
      "image": "...",
      "caption": "...",
      "tags": ["..."],
      "score": 0.89
    }
  ],
  "summary": ""
}
```

### 3. 案例列表 (GET /api/list)

获取所有缺陷案例列表。

**参数:**
- `limit` (int, optional, default=10): 返回数量限制
- `offset` (int, optional, default=0): 偏移量

### 4. 案例详情 (GET /api/{case_id})

根据 ID 获取特定案例的详细信息。

**响应示例:**
```json
{
  "id": "...",
  "image": "...",
  "caption": "...",
  "tags": ["..."]
}
```

### 5. 智能对话 (POST /api/chat)

与系统进行自然语言交互。

**参数:**
- `message` (string, required): 用户消息内容
- `image` (file, optional): 附加图片（可选）

## 🎨 UI 界面特点

- **现代化设计**: 渐变色背景和卡片式布局
- **响应式设计**: 完美适配桌面和移动设备
- **流畅动画**: 悬停效果和页面过渡动画
- **用户友好**: 简洁直观的操作界面，即学即用

## 🔐 数据隐私

- 所有数据处理在本地完成，不会上传到云端
- 用户图片和案例文件存储在本地文件系统
- 支持离线运行，保护企业数据安全

## 📊 性能指标

| 指标 | 数值 |
|------|------|
| 搜索响应时间 | <100ms (索引后) |
| 图像编码时间 | ~500ms |
| LLM 对话延迟 | <2s (首条消息) |
| 支持并发 | 取决于硬件配置 |

## 🐛 已知限制

- 目前案例列表功能暂时返回空列表，正在开发完善中
- 图像搜索需要 GPU 支持以获得最佳性能
- 大模型首次加载可能需要几分钟（第一次运行时）

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 许可证

本项目采用 MIT 许可协议。详见 [LICENSE](LICENSE) 文件。

## 🙏 致谢

- **Vue.js**: 前端框架
- **FastAPI**: 后端 Web 框架
- **Element Plus**: UI 组件库
- **OpenAI CLIP**: 图像编码模型
- **BAAI**: Reranker 模型贡献者
- **Qwen**: 阿里云通义千问大模型

---

**作者**: [Max Chen]
**邮箱**: 115788446@qq.com
**日期**: 2026-01-01