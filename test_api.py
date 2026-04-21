from llm_api import chat_with_deepseek, extract_python_code

# 【注意】把下面这里的 sk-xxx 换成你刚才申请的真实 API Key！
MY_API_KEY = "YOUR_DEEPSEEK_API_KEY" 

print("--- 测试 1：请求 DeepSeek 接口 ---")
system_msg = "你是一个顶级的Python程序员，只写代码，不解释。"
user_msg = "请帮我写一个 python 函数，计算两个数的和，并调用打印结果。"

print("正在呼叫 DeepSeek 大脑，请稍候...")
response_text = chat_with_deepseek(system_msg, user_msg, MY_API_KEY)

print("\n--- 大模型的原始回复 ---")
print(response_text)

print("\n--- 测试 2：提取纯净代码 ---")
pure_code = extract_python_code(response_text)
print("提取成功！纯净代码如下：")
print("==================")
print(pure_code)
print("==================")
