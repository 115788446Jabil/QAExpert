from fastapi import APIRouter, HTTPException, Query, UploadFile, File, Form
from app.database.data_manager import DataManager

router = APIRouter()

# 初始化数据管理器
data_manager = DataManager()

@router.get("/search")
def search_cases(
    query: str = Query(..., description="搜索关键词"),
    top_k: int = Query(10, ge=1, le=50, description="返回结果数量")
):
    """搜索缺陷案例"""
    try:
        results, message = data_manager.search_by_text(query, top_k=top_k)
        if results is None:
            raise HTTPException(status_code=500, detail=message)
        return {"results": results}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"搜索失败: {str(e)}")

@router.get("/text")
def search_text(
    query: str = Query(..., description="搜索关键词"),
    top_k: int = Query(10, ge=1, le=50, description="返回结果数量")
):
    """文本搜索缺陷案例"""
    try:
        results, message = data_manager.search_by_text(query, top_k=top_k)
        if results is None:
            raise HTTPException(status_code=500, detail=message)
        return {"results": results, "summary": ""}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"搜索失败: {str(e)}")

@router.post("/image")
async def search_image(
    image: UploadFile = File(..., description="上传的缺陷图片")
):
    """图像搜索缺陷案例"""
    try:
        # 读取图片文件
        image_data = await image.read()
        # 实现图像搜索逻辑
        results, message = data_manager.search_by_image(image_data, top_k=10)
        if results is None:
            raise HTTPException(status_code=500, detail=message)
        return {"results": results, "summary": ""}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"图像搜索失败: {str(e)}")

@router.get("/list")
def list_cases(
    limit: int = Query(10, ge=1, le=100, description="返回结果数量"),
    offset: int = Query(0, ge=0, description="偏移量")
):
    """获取缺陷案例列表"""
    try:
        # 暂时返回空列表，因为 DataManager 没有实现获取案例列表的方法
        # 实际项目中需要根据向量库的能力实现此功能
        return {"cases": []}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取案例列表失败: {str(e)}")

@router.get("/{case_id}")
def get_case(case_id: str):
    """获取缺陷案例详情"""
    try:
        case = data_manager.get_case_by_id(case_id)
        if not case:
            raise HTTPException(status_code=404, detail="案例不存在")
        return case
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取案例详情失败: {str(e)}")

@router.post("/chat")
async def chat_with_system(
    message: str = Form(..., description="用户消息"),
    image: UploadFile = File(None, description="可选的附加图片")
):
    """与系统进行聊天对话"""
    try:
        # 处理图片（如果有）
        image_data = None
        if image:
            image_data = await image.read()
        
        # 调用数据管理器的聊天方法
        response, message_text = data_manager.chat_with_context(message, image_data)
        if response is None:
            raise HTTPException(status_code=500, detail=message_text)
        
        return response
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"聊天失败: {str(e)}")
