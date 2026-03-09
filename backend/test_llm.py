from app.models.llm import get_llm_model

# 测试LLM模型加载
try:
    print("正在加载Qwen3.5-9B模型...")
    llm = get_llm_model()
    print("模型加载成功！")
    
    # 测试生成总结
    test_cases = """1. 缺陷类型：表面划痕
   位置：产品外壳
   原因：生产过程中搬运不当
   解决方案：增加缓冲材料，改进搬运流程

2. 缺陷类型：尺寸偏差
   位置：零件接口
   原因：模具磨损
   解决方案：更换模具，定期检测"""
    
    print("测试生成总结...")
    summary = llm.generate_summary(test_cases)
    print("生成结果：")
    print(summary)
    
    print("测试完成！")
    7
except Exception as e:
    print(f"测试失败：{e}")
