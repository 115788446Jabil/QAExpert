from app.database.chroma_db import get_chroma_db
from app.models.embedding import get_embedding_model
from app.models.llm import get_llm_model
from app.models.reranker import get_rerank_model
from config import RETRIEVE_CONFIG
import json
from datetime import datetime
import os
import requests
from config import IMAGES_DIR

class DataManager:
    """数据管理器"""
    
    def __init__(self):
        """初始化"""
        self.db = get_chroma_db()
        self.embedding_model = get_embedding_model()
        self.llm_model = get_llm_model()
        self.rerank_model = get_rerank_model()
    
    def preprocess_query_with_llm(self, user_query):
        """使用LLM预处理用户问题"""
        try:
            # 构建prompt进行问题预处理
            prompt = f"""你是工厂缺陷检索系统的预处理器。用户的原始问题是：
'{user_query}'

请将这个问题改写成更适合缺陷检索的标准描述，包含缺陷特征、位置等信息。
只输出改写后的问题描述，不要有额外说明。"""
            
            response = requests.post(
                self.llm_model.ollama_url,
                json={
                    "model": self.llm_model.model_name,
                    "prompt": prompt,
                    "stream": False,
                    "options": {"temperature": 0.3, "top_p": 0.8}
                }
            )
            response.raise_for_status()
            result = response.json()
            preprocessed_query = result.get("response", user_query).strip()
            return preprocessed_query if preprocessed_query else user_query
        except Exception as e:
            print(f"LLM预处理问题失败: {e}，使用原始问题")
            return user_query
    
    def add_defect_case(self, defect_id, defect_name, defect_position, defect_reason, solution, image_path):
        """添加缺陷案例"""
        try:
            # 生成文本描述并截断到合理长度
            text_description = f"{defect_name}，位置：{defect_position}，原因：{defect_reason}，解决方案：{solution}"
            # CLIP 模型的文本长度限制为 77 个 token，截断文本
            max_length = 50  # 保守起见，设置为 50 个字符
            text_description = text_description[:max_length]
            
            # 生成文本向量
            text_embedding = self.embedding_model.encode_text(text_description)
            if text_embedding is None:
                return False, "文本编码失败"
            
            # 生成元数据
            metadata = {
                "defect_id": defect_id,
                "defect_name": defect_name,
                "defect_position": defect_position,
                "defect_reason": defect_reason,
                "solution": solution,
                "image_path": image_path,
                "create_time": datetime.now().isoformat()
            }
            
            # 添加到向量库
            success = self.db.add(
                ids=[defect_id],
                embeddings=[text_embedding.tolist()],
                metadatas=[metadata]
            )
            
            if success:
                return True, "添加成功"
            else:
                return False, "添加失败"
        except Exception as e:
            print(f"添加缺陷案例失败: {e}")
            return False, str(e)
    
    def search_by_text(self, text, top_k=10):
        """根据文本搜索"""
        try:
            # 第一步：使用LLM预处理用户问题
            print(f"原始问题: {text}")
            preprocessed_text = self.preprocess_query_with_llm(text)
            print(f"预处理后: {preprocessed_text}")
            
            # 截断文本以避免长度限制
            max_length = 50
            query_text = preprocessed_text[:max_length]
            
            # 生成查询向量
            query_embedding = self.embedding_model.encode_text(query_text)
            if query_embedding is None:
                return None, "文本编码失败"
            
            # 搜索 (获取比top_k更多的结果用于rerank)
            retrieve_top_k = RETRIEVE_CONFIG.get("top_k", 10)
            results = self.db.query(
                query_embeddings=[query_embedding.tolist()],
                n_results=retrieve_top_k
            )
            
            if results:
                # 处理初始结果
                matched_cases = []
                documents_for_rerank = []
                
                for i in range(len(results["ids"][0])):
                    case = {
                        "defect_id": results["ids"][0][i],
                        "defect_name": results["metadatas"][0][i]["defect_name"],
                        "image_path": results["metadatas"][0][i]["image_path"],
                        "similarity": 1 - results["distances"][0][i],  # 转换为相似度
                        "defect_reason": results["metadatas"][0][i]["defect_reason"],
                        "defect_position": results["metadatas"][0][i]["defect_position"],
                        "solution": results["metadatas"][0][i]["solution"]
                    }
                    matched_cases.append(case)
                    # 构建用于rerank的文档
                    doc_text = f"缺陷类型：{case['defect_name']}，位置：{case['defect_position']}，原因：{case['defect_reason']}"
                    documents_for_rerank.append(doc_text)
                
                # 第二步：使用reranker重排结果
                rerank_top_k = RETRIEVE_CONFIG.get("rerank_top_k", 5)
                if len(matched_cases) > 0:
                    try:
                        # 获取rerank分数
                        reranked_docs, rerank_scores = self.rerank_model.rerank(
                            preprocessed_text,
                            documents_for_rerank
                        )
                        
                        # 根据rerank结果重新排序
                        reranked_indices = [documents_for_rerank.index(doc) for doc in reranked_docs]
                        reranked_cases = [matched_cases[i] for i in reranked_indices[:rerank_top_k]]
                        
                        # 添加rerank分数
                        for i, case in enumerate(reranked_cases):
                            case["rerank_score"] = float(rerank_scores[i])
                        
                        return reranked_cases, "搜索成功"
                    except Exception as e:
                        print(f"Rerank失败，使用原始结果: {e}")
                        return matched_cases[:rerank_top_k], "搜索成功"
                else:
                    return matched_cases, "搜索成功"
            else:
                return [], "搜索成功"
        except Exception as e:
            print(f"文本搜索失败: {e}")
            return None, str(e)
    
    def search_by_image(self, image, top_k=10):
        """根据图片搜索"""
        try:
            # 生成查询向量
            query_embedding = self.embedding_model.encode_image(image)
            if query_embedding is None:
                return None, "图片编码失败"
            
            # 搜索 (获取比top_k更多的结果用于rerank)
            retrieve_top_k = RETRIEVE_CONFIG.get("top_k", 10)
            results = self.db.query(
                query_embeddings=[query_embedding.tolist()],
                n_results=retrieve_top_k
            )
            
            if results:
                # 处理结果
                matched_cases = []
                documents_for_rerank = []
                
                for i in range(len(results["ids"][0])):
                    case = {
                        "defect_id": results["ids"][0][i],
                        "defect_name": results["metadatas"][0][i]["defect_name"],
                        "image_path": results["metadatas"][0][i]["image_path"],
                        "similarity": 1 - results["distances"][0][i],  # 转换为相似度
                        "defect_reason": results["metadatas"][0][i]["defect_reason"],
                        "defect_position": results["metadatas"][0][i]["defect_position"],
                        "solution": results["metadatas"][0][i]["solution"]
                    }
                    matched_cases.append(case)
                    # 构建用于rerank的文档
                    doc_text = f"缺陷类型：{case['defect_name']}，位置：{case['defect_position']}，原因：{case['defect_reason']}"
                    documents_for_rerank.append(doc_text)
                
                # 使用reranker重排结果
                rerank_top_k = RETRIEVE_CONFIG.get("rerank_top_k", 5)
                if len(matched_cases) > 0:
                    try:
                        # 使用相似度作为查询文本进行rerank
                        query_text = "缺陷图像检索"
                        reranked_docs, rerank_scores = self.rerank_model.rerank(
                            query_text,
                            documents_for_rerank
                        )
                        
                        # 根据rerank结果重新排序
                        reranked_indices = [documents_for_rerank.index(doc) for doc in reranked_docs]
                        reranked_cases = [matched_cases[i] for i in reranked_indices[:rerank_top_k]]
                        
                        # 添加rerank分数
                        for i, case in enumerate(reranked_cases):
                            case["rerank_score"] = float(rerank_scores[i])
                        
                        return reranked_cases, "搜索成功"
                    except Exception as e:
                        print(f"Rerank失败，使用原始结果: {e}")
                        return matched_cases[:rerank_top_k], "搜索成功"
                else:
                    return matched_cases, "搜索成功"
            else:
                return [], "搜索成功"
        except Exception as e:
            print(f"图片搜索失败: {e}")
            return None, str(e)
    
    def get_case_by_id(self, defect_id):
        """根据 ID 获取案例"""
        try:
            results = self.db.get(ids=[defect_id])
            if results and results["ids"]:
                return results["metadatas"][0]
            else:
                return None
        except Exception as e:
            print(f"获取案例失败: {e}")
            return None
    
    def update_case(self, defect_id, **kwargs):
        """更新案例"""
        try:
            # 获取现有案例
            existing_case = self.get_case_by_id(defect_id)
            if not existing_case:
                return False, "案例不存在"
            
            # 更新元数据
            existing_case.update(kwargs)
            
            # 重新生成文本描述和向量
            text_description = f"{existing_case['defect_name']}，位置：{existing_case['defect_position']}，原因：{existing_case['defect_reason']}，解决方案：{existing_case['solution']}"
            text_embedding = self.embedding_model.encode_text(text_description)
            if text_embedding is None:
                return False, "文本编码失败"
            
            # 更新向量库
            success = self.db.update(
                ids=[defect_id],
                embeddings=[text_embedding.tolist()],
                metadatas=[existing_case]
            )
            
            if success:
                return True, "更新成功"
            else:
                return False, "更新失败"
        except Exception as e:
            print(f"更新案例失败: {e}")
            return False, str(e)
    
    def delete_case(self, defect_id):
        """删除案例"""
        try:
            success = self.db.delete(ids=[defect_id])
            if success:
                return True, "删除成功"
            else:
                return False, "删除失败"
        except Exception as e:
            print(f"删除案例失败: {e}")
            return False, str(e)
    
    def chat_with_context(self, message, image_data=None):
        """与系统进行聊天对话"""
        try:
            # 检索相关案例
            relevant_cases = []
            
            # 如果有图片，进行图像搜索
            if image_data:
                image_results, msg = self.search_by_image(image_data, top_k=3)
                if image_results:
                    relevant_cases.extend(image_results)
            
            # 如果有文本，进行文本搜索
            if message:
                text_results, msg = self.search_by_text(message, top_k=3)
                if text_results:
                    relevant_cases.extend(text_results)
            
            # 去重（基于defect_id）
            seen_ids = set()
            unique_cases = []
            for case in relevant_cases:
                if case['defect_id'] not in seen_ids:
                    seen_ids.add(case['defect_id'])
                    unique_cases.append(case)
            
            # 限制最多5个案例
            unique_cases = unique_cases[:5]
            
            # 使用LLM生成聊天回复
            if unique_cases:
                # 构建上下文
                context = "以下是相关的缺陷案例：\n"
                for i, case in enumerate(unique_cases, 1):
                    context += f"{i}. 缺陷：{case['defect_name']}\n"
                    context += f"   位置：{case['defect_position']}\n"
                    context += f"   原因：{case['defect_reason']}\n"
                    context += f"   解决方案：{case['solution']}\n\n"
                
                # 构建聊天prompt
                prompt = f"""你是工厂缺陷诊断助手。用户的问题是："{message}"

{context}

请基于以上相关案例，为用户提供专业的缺陷诊断建议和解决方案。
回复要简洁明了，包含关键信息。如果有相关图片，请在回复中提及。
直接给出建议，不要说"根据案例"之类的客套话。"""
                
                # 调用LLM
                response = requests.post(
                    self.llm_model.ollama_url,
                    json={
                        "model": self.llm_model.model_name,
                        "prompt": prompt,
                        "stream": False,
                        "options": {"temperature": 0.7, "top_p": 0.9}
                    }
                )
                response.raise_for_status()
                result = response.json()
                llm_response = result.get("response", "").strip()
                
                # 构建返回数据
                chat_response = {
                    "message": llm_response,
                    "images": [case['image_path'] for case in unique_cases if case['image_path']]
                }
                
                return chat_response, "聊天成功"
            else:
                # 没有找到相关案例
                default_response = {
                    "message": "抱歉，我没有找到相关的缺陷案例。请提供更详细的缺陷描述，我会尽力帮助您。",
                    "images": []
                }
                return default_response, "无相关案例"
                
        except Exception as e:
            print(f"聊天失败: {e}")
            return None, str(e)

# 全局数据管理器实例
data_manager = None

def get_data_manager():
    """获取数据管理器实例"""
    global data_manager
    if data_manager is None:
        data_manager = DataManager()
    return data_manager