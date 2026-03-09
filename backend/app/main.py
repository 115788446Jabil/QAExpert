from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import router as api_router

# 创建 FastAPI 应用实例
app = FastAPI(
    title="QA Expert API",
    description="缺陷案例检索系统 API",
    version="1.0.0"
)

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应该设置具体的前端域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册 API 路由
app.include_router(api_router, prefix="/api")

# 健康检查端点
@app.get("/")
def read_root():
    return {"message": "QA Expert API is running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}