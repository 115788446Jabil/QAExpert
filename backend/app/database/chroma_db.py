import chromadb
from chromadb.config import Settings
from config import VECTOR_DB_CONFIG

class ChromaDB:
    """Chroma 向量库管理"""
    
    def __init__(self):
        """初始化向量库"""
        self.client = chromadb.Client(
            Settings(
                persist_directory=VECTOR_DB_CONFIG["persist_directory"],
                anonymized_telemetry=False
            )
        )
        self.collection_name = VECTOR_DB_CONFIG["collection_name"]
        self.embedding_dim = VECTOR_DB_CONFIG["embedding_dim"]
        
        # 获取或创建集合
        self.collection = self.client.get_or_create_collection(
            name=self.collection_name,
            metadata={"embedding_dim": self.embedding_dim}
        )
    
    def add(self, ids, embeddings, metadatas=None):
        """添加向量到库中"""
        try:
            self.collection.add(
                ids=ids,
                embeddings=embeddings,
                metadatas=metadatas
            )
            return True
        except Exception as e:
            print(f"添加向量失败: {e}")
            return False
    
    def query(self, query_embeddings, n_results=10):
        """查询相似向量"""
        try:
            results = self.collection.query(
                query_embeddings=query_embeddings,
                n_results=n_results,
                include=["metadatas", "distances"]
            )
            return results
        except Exception as e:
            print(f"查询向量失败: {e}")
            return None
    
    def get(self, ids):
        """根据 ID 获取向量"""
        try:
            results = self.collection.get(
                ids=ids,
                include=["metadatas", "embeddings"]
            )
            return results
        except Exception as e:
            print(f"获取向量失败: {e}")
            return None
    
    def update(self, ids, embeddings=None, metadatas=None):
        """更新向量"""
        try:
            self.collection.update(
                ids=ids,
                embeddings=embeddings,
                metadatas=metadatas
            )
            return True
        except Exception as e:
            print(f"更新向量失败: {e}")
            return False
    
    def delete(self, ids):
        """删除向量"""
        try:
            self.collection.delete(ids=ids)
            return True
        except Exception as e:
            print(f"删除向量失败: {e}")
            return False
    
    def count(self):
        """获取向量数量"""
        try:
            return self.collection.count()
        except Exception as e:
            print(f"获取向量数量失败: {e}")
            return 0

# 全局向量库实例
chroma_db = None

def get_chroma_db():
    """获取向量库实例"""
    global chroma_db
    if chroma_db is None:
        chroma_db = ChromaDB()
    return chroma_db