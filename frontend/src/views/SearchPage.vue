<template>
  <div class="chat-page">
    <el-card class="chat-card">
      <template #header>
        <h2>缺陷诊断助手</h2>
      </template>

      <!-- 聊天消息区域 -->
      <div class="chat-messages" ref="messagesContainer">
        <div v-for="(message, index) in messages" :key="index"
             :class="['message', message.type === 'user' ? 'user-message' : 'system-message']">
          <div class="message-content">
            <div class="message-text" v-html="formatMessage(message.text)"></div>
            <div v-if="message.images && message.images.length > 0" class="message-images">
              <el-image
                v-for="(image, imgIndex) in message.images"
                :key="imgIndex"
                :src="image"
                class="message-image"
                :preview-src-list="message.images"
                fit="cover"
              />
            </div>
          </div>
        </div>

        <!-- 加载状态 -->
        <div v-if="loading" class="loading-message">
          <el-icon class="is-loading">
            <Loading />
          </el-icon>
          <span>正在分析中...</span>
        </div>
      </div>

      <!-- 输入区域 -->
      <div class="chat-input">
        <el-form @submit.prevent="sendMessage" class="input-form">
          <div class="input-row">
            <el-input
              v-model="inputMessage"
              placeholder="描述您的缺陷问题..."
              class="message-input"
              :disabled="loading"
              @keydown.enter.prevent="sendMessage"
            />

            <el-upload
              class="image-upload"
              action=""
              :auto-upload="false"
              :on-change="handleImageSelect"
              :show-file-list="false"
              accept="image/*"
              :disabled="loading"
            >
              <el-button type="default" :icon="PictureFilled" :disabled="loading">
                图片
              </el-button>
            </el-upload>

            <el-button
              type="primary"
              @click="sendMessage"
              :loading="loading"
              :disabled="!inputMessage.trim() && !selectedImage"
              :icon="ArrowRight"
            >
              发送
            </el-button>
          </div>

          <!-- 选中的图片预览 -->
          <div v-if="selectedImage" class="selected-image-preview">
            <el-image :src="selectedImage" class="preview-image" />
            <el-button
              type="danger"
              size="small"
              @click="removeImage"
              :icon="Close"
            >
              移除
            </el-button>
          </div>
        </el-form>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, nextTick, onMounted } from 'vue'
import axios from 'axios'
import { ArrowRight, PictureFilled, Close, Loading } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'

const messages = ref([])
const inputMessage = ref('')
const selectedImage = ref(null)
const selectedFile = ref(null)
const loading = ref(false)
const messagesContainer = ref(null)

// 格式化消息文本（支持换行）
const formatMessage = (text) => {
  return text.replace(/\n/g, '<br>')
}

// 处理图片选择
const handleImageSelect = (file) => {
  if (file.raw) {
    selectedImage.value = URL.createObjectURL(file.raw)
    selectedFile.value = file.raw
  }
}

// 移除选中的图片
const removeImage = () => {
  selectedImage.value = null
  selectedFile.value = null
}

// 发送消息
const sendMessage = async () => {
  if (!inputMessage.value.trim() && !selectedImage.value) return

  // 添加用户消息
  const userMessage = {
    type: 'user',
    text: inputMessage.value,
    images: selectedImage.value ? [selectedImage.value] : []
  }
  messages.value.push(userMessage)

  // 清空输入
  const messageToSend = inputMessage.value
  const fileToSend = selectedFile.value
  inputMessage.value = ''
  selectedImage.value = null
  selectedFile.value = null

  // 滚动到底部
  await nextTick()
  scrollToBottom()

  // 发送请求
  loading.value = true
  try {
    const formData = new FormData()
    formData.append('message', messageToSend)
    if (fileToSend) {
      formData.append('image', fileToSend)
    }

    const response = await axios.post('http://localhost:8000/api/chat', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })

    // 添加系统回复
    const systemMessage = {
      type: 'system',
      text: response.data.message,
      images: response.data.images || []
    }
    messages.value.push(systemMessage)

    // 滚动到底部
    await nextTick()
    scrollToBottom()

  } catch (error) {
    console.error('发送消息失败:', error)
    ElMessage.error('发送消息失败，请重试')

    // 添加错误消息
    const errorMessage = {
      type: 'system',
      text: '抱歉，处理您的请求时出现错误。请稍后重试。',
      images: []
    }
    messages.value.push(errorMessage)

    await nextTick()
    scrollToBottom()
  } finally {
    loading.value = false
  }
}

// 滚动到底部
const scrollToBottom = () => {
  if (messagesContainer.value) {
    messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
  }
}

// 组件挂载时滚动到底部
onMounted(() => {
  scrollToBottom()
})
</script>

<style scoped>
.chat-page {
  padding: 20px 0;
  height: calc(100vh - 80px);
  display: flex;
  flex-direction: column;
}

.chat-card {
  flex: 1;
  display: flex;
  flex-direction: column;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
  margin: 0 20px;
}

.chat-card h2 {
  margin: 0;
  font-size: 18px;
  font-weight: bold;
  color: #303133;
}

/* 聊天消息区域 */
.chat-messages {
  flex: 1;
  overflow-y: auto;
  padding: 20px;
  display: flex;
  flex-direction: column;
  gap: 16px;
  min-height: 300px;
  max-height: calc(100vh - 300px);
}

.message {
  display: flex;
  margin-bottom: 12px;
}

.user-message {
  justify-content: flex-end;
}

.system-message {
  justify-content: flex-start;
}

.message-content {
  max-width: 70%;
  padding: 12px 16px;
  border-radius: 18px;
  word-wrap: break-word;
  white-space: pre-wrap;
}

.user-message .message-content {
  background-color: #409eff;
  color: white;
  border-bottom-right-radius: 4px;
}

.system-message .message-content {
  background-color: #f5f5f5;
  color: #303133;
  border-bottom-left-radius: 4px;
}

.message-text {
  line-height: 1.4;
  margin-bottom: 8px;
}

.message-images {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 8px;
}

.message-image {
  width: 120px;
  height: 120px;
  border-radius: 8px;
  cursor: pointer;
}

.loading-message {
  display: flex;
  align-items: center;
  gap: 8px;
  color: #909399;
  font-style: italic;
}

/* 输入区域 */
.chat-input {
  border-top: 1px solid #ebeef5;
  padding: 20px;
  background-color: #fafafa;
}

.input-form {
  width: 100%;
}

.input-row {
  display: flex;
  align-items: flex-end;
  gap: 12px;
  margin-bottom: 12px;
}

.message-input {
  flex: 1;
}

.image-upload {
  flex-shrink: 0;
}

.selected-image-preview {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px;
  background-color: white;
  border-radius: 8px;
  border: 1px solid #dcdfe6;
}

.preview-image {
  width: 80px;
  height: 80px;
  border-radius: 4px;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .chat-page {
    height: calc(100vh - 60px);
  }

  .chat-card {
    margin: 0 10px;
  }

  .chat-messages {
    padding: 10px;
    max-height: calc(100vh - 250px);
  }

  .message-content {
    max-width: 85%;
  }

  .input-row {
    flex-direction: column;
    align-items: stretch;
  }

  .message-input {
    order: 1;
  }

  .image-upload {
    order: 2;
    align-self: flex-start;
  }

  .selected-image-preview {
    flex-direction: column;
    align-items: flex-start;
  }

  .preview-image {
    align-self: center;
  }
}
</style>