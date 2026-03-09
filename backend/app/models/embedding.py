from transformers import CLIPProcessor, CLIPModel, CLIPTokenizer
import torch
from config import MODEL_CONFIG
from PIL import Image
import io

class EmbeddingModel:
    """多模态 Embedding 模型"""
    
    def __init__(self):
        """初始化模型"""
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model = CLIPModel.from_pretrained(MODEL_CONFIG["clip_model"]).to(self.device)
        self.processor = CLIPProcessor.from_pretrained(MODEL_CONFIG["clip_model"])
        self.tokenizer = CLIPTokenizer.from_pretrained(MODEL_CONFIG["clip_model"])
    
    def encode_image(self, image):
        """编码图片为向量"""
        try:
            # 确保输入是 PIL Image
            if isinstance(image, bytes):
                image = Image.open(io.BytesIO(image))
            elif not isinstance(image, Image.Image):
                image = Image.fromarray(image)
            
            inputs = self.processor(images=image, return_tensors="pt").to(self.device)
            with torch.no_grad():
                # 正确调用模型获取图片特征
                outputs = self.model.vision_model(**inputs)
                embedding = outputs.pooler_output
            
            # 归一化
            embedding = torch.nn.functional.normalize(embedding, dim=1)
            return embedding.cpu().detach().numpy()[0]
        except Exception as e:
            print(f"图片编码失败: {e}")
            return None
    
    def encode_text(self, text):
        """编码文本为向量"""
        try:
            # 使用 tokenizer 处理文本（而不是 processor）
            inputs = self.tokenizer(
                text=text,
                return_tensors="pt",
                truncation=True,
                max_length=77,
                padding=True
            ).to(self.device)
            
            with torch.no_grad():
                # 使用文本模型编码
                outputs = self.model.text_model(**inputs)
                embedding = outputs.pooler_output
            
            # 归一化
            embedding = torch.nn.functional.normalize(embedding, dim=1)
            return embedding.cpu().detach().numpy()[0]
        except Exception as e:
            print(f"文本编码失败: {e}")
            return None

# 全局模型实例
embedding_model = None

def get_embedding_model():
    """获取 Embedding 模型实例"""
    global embedding_model
    if embedding_model is None:
        embedding_model = EmbeddingModel()
    return embedding_model