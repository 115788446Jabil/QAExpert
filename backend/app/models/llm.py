import requests
from config import MODEL_CONFIG

class LLMModel:
    """大语言模型（使用本地ollama服务）"""
    
    def __init__(self):
        """初始化模型"""
        self.ollama_url = "http://localhost:11434/api/generate"
        self.model_name = MODEL_CONFIG["llm_model"]
    
    def generate_summary(self, retrieved_cases):
        """生成缺陷原因与解决方案总结"""
        try:
            # 构建 prompt
            prompt_template = """
你是工厂缺陷分析专家，请根据以下历史缺陷案例，总结该缺陷的原因与解决方案。
要求：
1. 使用简洁、专业的工业语言；
2. 分点列出原因和解决方案；
3. 仅基于提供的案例输出，不编造信息。

历史案例：
{retrieved_cases}

输出格式：
缺陷类型：xxx
缺陷原因：
1. xxx
2. xxx
解决方案：
1. xxx
2. xxx
"""
            
            prompt = prompt_template.format(retrieved_cases=retrieved_cases)
            
            # 调用ollama API
            payload = {
                "model": self.model_name,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "top_p": 0.95
                }
            }
            
            response = requests.post(self.ollama_url, json=payload)
            response.raise_for_status()
            
            result = response.json()
            summary = result.get("response", "")
            
            return summary
        except Exception as e:
            print(f"生成总结失败: {e}")
            return "生成总结失败，请重试"

# 全局模型实例
llm_model = None

def get_llm_model():
    """获取 LLM 模型实例"""
    global llm_model
    if llm_model is None:
        llm_model = LLMModel()
    return llm_model