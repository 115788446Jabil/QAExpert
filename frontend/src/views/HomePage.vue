<template>
  <div class="home-page">
    <el-card class="hero-card">
      <div class="hero-content">
        <h2>工厂缺陷图文检索系统</h2>
        <p>基于AI的缺陷分析与检索平台，支持文本和图像搜索，自动生成缺陷原因与解决方案</p>
        <div class="action-buttons">
          <router-link to="/search">
            <el-button type="primary" size="large">
              <el-icon><Search /></el-icon>
              开始搜索
            </el-button>
          </router-link>
          <router-link to="/cases">
            <el-button type="default" size="large">
              <el-icon><Document /></el-icon>
              查看缺陷案例
            </el-button>
          </router-link>
        </div>
      </div>
    </el-card>
    
    <div class="features-section">
      <h3>系统功能</h3>
      <el-row :gutter="20">
        <el-col :span="6">
          <el-card class="feature-card" shadow="hover">
            <div class="feature-icon">
              <el-icon class="icon"><Search /></el-icon>
            </div>
            <h4>多模态搜索</h4>
            <p>支持文本到图像、图像到图像、文本到文本的跨模态检索</p>
          </el-card>
        </el-col>
        <el-col :span="6">
          <el-card class="feature-card" shadow="hover">
            <div class="feature-icon">
              <el-icon class="icon"><Cpu /></el-icon>
            </div>
            <h4>智能分析</h4>
            <p>基于Qwen3.5-9B模型自动分析缺陷原因并生成解决方案</p>
          </el-card>
        </el-col>
        <el-col :span="6">
          <el-card class="feature-card" shadow="hover">
            <div class="feature-icon">
              <el-icon class="icon"><Document /></el-icon>
            </div>
            <h4>案例管理</h4>
            <p>支持添加、查看和管理缺陷案例，建立企业缺陷知识库</p>
          </el-card>
        </el-col>
        <el-col :span="6">
          <el-card class="feature-card" shadow="hover">
            <div class="feature-icon">
              <el-icon class="icon"><Clock /></el-icon>
            </div>
            <h4>快速响应</h4>
            <p>本地部署，响应迅速，保护企业数据安全</p>
          </el-card>
        </el-col>
      </el-row>
    </div>
  </div>
</template>

<script setup>
import { Search, Document, Cpu, Clock } from '@element-plus/icons-vue'
</script>

<style scoped>
.home-page {
  padding: 20px 0;
}

.hero-card {
  margin-bottom: 40px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

.hero-content {
  text-align: center;
  padding: 60px 20px;
}

.hero-content h2 {
  font-size: 32px;
  color: #303133;
  margin-bottom: 16px;
  font-weight: bold;
}

.hero-content p {
  font-size: 18px;
  color: #606266;
  margin-bottom: 32px;
  max-width: 800px;
  margin-left: auto;
  margin-right: auto;
}

.action-buttons {
  display: flex;
  gap: 20px;
  justify-content: center;
  flex-wrap: wrap;
}

.features-section {
  margin-top: 60px;
}

.features-section h3 {
  text-align: center;
  font-size: 24px;
  color: #303133;
  margin-bottom: 32px;
  font-weight: bold;
}

.feature-card {
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  padding: 30px 20px;
}

.feature-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.feature-icon {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  background-color: #ecf5ff;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 20px;
}

.feature-icon .icon {
  font-size: 30px;
  color: #409EFF;
}

@media (max-width: 768px) {
  .hero-content h2 {
    font-size: 24px;
  }

  .hero-content p {
    font-size: 16px;
  }

  .action-buttons {
    flex-direction: column;
    align-items: center;
  }

  .features-section h3 {
    font-size: 20px;
  }
}


.feature-card h4 {
  color: #303133;
  margin-bottom: 12px;
  font-size: 18px;
  font-weight: bold;
}

.feature-card p {
  color: #606266;
  font-size: 14px;
  line-height: 1.5;
}
</style>