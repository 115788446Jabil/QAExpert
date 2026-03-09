import os
from pathlib import Path

# 项目根目录
PROJECT_ROOT = Path(__file__).parent

# 数据目录
DATA_DIR = PROJECT_ROOT.parent / "data"
IMAGES_DIR = DATA_DIR / "images"
CASES_DIR = DATA_DIR / "cases"

# 模型配置
MODEL_CONFIG = {
    "clip_model": "openai/clip-vit-base-patch32",
    "reranker_model": "BAAI/bge-reranker-v2-m3",
    "llm_model": "qwen3.5:9b",
    "llm_quantization": {
        "load_in_4bit": True,
        "bnb_4bit_quant_type": "nf4",
        "bnb_4bit_compute_dtype": "float16"
    }
}

# 向量库配置
VECTOR_DB_CONFIG = {
    "persist_directory": str(PROJECT_ROOT / "vector_db"),
    "collection_name": "defect_cases",
    "embedding_dim": 512
}

# API 配置
API_CONFIG = {
    "host": "0.0.0.0",
    "port": 8000,
    "debug": True
}

# 检索配置
RETRIEVE_CONFIG = {
    "top_k": 10,
    "rerank_top_k": 5
}

# 确保目录存在
for dir_path in [IMAGES_DIR, CASES_DIR, Path(VECTOR_DB_CONFIG["persist_directory"])]:
    dir_path.mkdir(exist_ok=True, parents=True)