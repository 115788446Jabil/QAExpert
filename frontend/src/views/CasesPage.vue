<template>
  <div class="cases-page">
    <el-card class="page-card">
      <template #header>
        <div class="card-header">
          <h2>缺陷案例管理</h2>
          <el-button type="primary" @click="showAddForm = !showAddForm" :icon="showAddForm ? 'Close' : 'Plus'">
            {{ showAddForm ? '取消' : '添加缺陷案例' }}
          </el-button>
        </div>
      </template>
      
      <!-- 添加缺陷案例表单 -->
      <el-form v-if="showAddForm" :model="newCase" @submit.prevent="addDefectCase" label-width="100px" class="add-form">
        <el-form-item label="缺陷类型" prop="defect_name" required>
          <el-input v-model="newCase.defect_name" placeholder="请输入缺陷类型" />
        </el-form-item>
        <el-form-item label="缺陷位置" prop="defect_position" required>
          <el-input v-model="newCase.defect_position" placeholder="请输入缺陷位置" />
        </el-form-item>
        <el-form-item label="缺陷原因" prop="defect_reason" required>
          <el-input type="textarea" v-model="newCase.defect_reason" placeholder="请输入缺陷原因" :rows="3" />
        </el-form-item>
        <el-form-item label="解决方案" prop="solution" required>
          <el-input type="textarea" v-model="newCase.solution" placeholder="请输入解决方案" :rows="3" />
        </el-form-item>
        <el-form-item label="上传图片">
          <el-upload
            class="avatar-uploader"
            action=""
            :auto-upload="false"
            :on-change="handleImageUpload"
            :show-file-list="false"
            accept="image/*"
          >
            <el-button type="primary">
              <el-icon><Upload /></el-icon>
              选择图片
            </el-button>
          </el-upload>
          <el-image v-if="newCaseImage" :src="newCaseImage" class="image-preview" :preview-src-list="[newCaseImage]" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" native-type="submit" class="submit-button">保存</el-button>
        </el-form-item>
      </el-form>
      
      <!-- 缺陷案例列表 -->
      <div class="cases-list">
        <h3>缺陷案例列表</h3>
        <el-empty v-if="defectCases.length === 0" description="暂无缺陷案例" />
        <el-row :gutter="20" v-else>
          <el-col v-for="(defectCase, index) in defectCases" :key="index" :span="8">
            <el-card class="case-card" :body-style="{ padding: '0px' }">
              <div v-if="defectCase.image_path" class="case-image">
                <el-image :src="defectCase.image_path" fit="cover" />
              </div>
              <div class="case-info">
                <h4>{{ defectCase.defect_name }}</h4>
                <p class="case-position">位置：{{ defectCase.defect_position }}</p>
                <p class="case-reason">原因：{{ defectCase.defect_reason }}</p>
                <p class="case-solution">解决方案：{{ defectCase.solution }}</p>
              </div>
            </el-card>
          </el-col>
        </el-row>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { Plus, Close, Upload } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'

const showAddForm = ref(false)
const newCase = ref({
  defect_name: '',
  defect_position: '',
  defect_reason: '',
  solution: ''
})
const newCaseImage = ref(null)
const defectCases = ref([])
const fileInput = ref(null)

const fetchDefectCases = async () => {
  try {
    const response = await axios.get('http://localhost:8000/api/cases/list')
    defectCases.value = response.data.cases
  } catch (error) {
    console.error('获取缺陷案例失败:', error)
    ElMessage.error('获取缺陷案例失败')
  }
}

const handleImageUpload = (file) => {
  if (file.raw) {
    newCaseImage.value = URL.createObjectURL(file.raw)
    fileInput.value = file.raw
  }
}

const addDefectCase = async () => {
  try {
    const formData = new FormData()
    formData.append('defect_name', newCase.value.defect_name)
    formData.append('defect_position', newCase.value.defect_position)
    formData.append('defect_reason', newCase.value.defect_reason)
    formData.append('solution', newCase.value.solution)
    if (fileInput.value) {
      formData.append('image', fileInput.value)
    }
    
    await axios.post('http://localhost:8000/api/cases', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
    
    // 重置表单
    newCase.value = {
      defect_name: '',
      defect_position: '',
      defect_reason: '',
      solution: ''
    }
    newCaseImage.value = null
    fileInput.value = null
    showAddForm.value = false
    
    // 重新获取案例列表
    await fetchDefectCases()
    ElMessage.success('添加缺陷案例成功')
  } catch (error) {
    console.error('添加缺陷案例失败:', error)
    ElMessage.error('添加缺陷案例失败')
  }
}

onMounted(() => {
  fetchDefectCases()
})
</script>

<style scoped>
.cases-page {
  padding: 20px 0;
}

.page-card {
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.card-header h2 {
  margin: 0;
  font-size: 18px;
  font-weight: bold;
  color: #303133;
}

.add-form {
  margin-bottom: 30px;
  padding: 20px;
  background-color: #f9f9f9;
  border-radius: 8px;
}

.image-preview {
  width: 200px;
  height: 200px;
  margin-top: 10px;
  border-radius: 4px;
  overflow: hidden;
}

.submit-button {
  margin-top: 10px;
}

.cases-list {
  margin-top: 30px;
}

.cases-list h3 {
  margin-bottom: 20px;
  font-size: 16px;
  font-weight: bold;
  color: #303133;
}

.case-card {
  margin-bottom: 20px;
  overflow: hidden;
  transition: transform 0.3s ease;
}

.case-card:hover {
  transform: translateY(-2px);
}

.case-image {
  height: 150px;
  overflow: hidden;
}

.case-info {
  padding: 15px;
}

.case-info h4 {
  margin: 0 0 10px 0;
  font-size: 16px;
  font-weight: bold;
  color: #303133;
}

.case-info p {
  margin: 5px 0;
  font-size: 14px;
  color: #606266;
  line-height: 1.4;
}

@media (max-width: 768px) {
  .card-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 10px;
  }

  .add-form {
    padding: 15px;
  }
}
</style>