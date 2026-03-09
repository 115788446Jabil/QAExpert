from transformers import AutoModelForSequenceClassification, AutoTokenizer
import torch
from config import MODEL_CONFIG

class RerankModel:
    """重排模型"""
    
    def __init__(self):
        """初始化模型"""
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.tokenizer = AutoTokenizer.from_pretrained(
            MODEL_CONFIG["reranker_model"]
        )
        self.model = AutoModelForSequenceClassification.from_pretrained(
            MODEL_CONFIG["reranker_model"]
        ).to(self.device)
    
    def rerank(self, query, documents):
        """对文档进行重排"""
        try:
            pairs = [[query, doc] for doc in documents]
            inputs = self.tokenizer(
                pairs,
                padding=True,
                truncation=True,
                return_tensors="pt"
            ).to(self.device)
            
            with torch.no_grad():
                scores = self.model(**inputs).logits.squeeze().cpu().numpy()
            
            # 按得分排序
            sorted_indices = scores.argsort()[::-1]
            sorted_documents = [documents[i] for i in sorted_indices]
            sorted_scores = [float(scores[i]) for i in sorted_indices]
            
            return sorted_documents, sorted_scores
        except Exception as e:
            print(f"重排失败: {e}")
            return documents, [0.0] * len(documents)

# 全局模型实例
rerank_model = None

def get_rerank_model():
    """获取重排模型实例"""
    global rerank_model
    if rerank_model is None:
        rerank_model = RerankModel()
    return rerank_model