from fastapi import APIRouter
from app.api import cases

router = APIRouter()

# 注册案例相关路由 - 包含所有端点
router.include_router(cases.router)
