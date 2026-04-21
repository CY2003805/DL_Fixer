from main_agent import auto_fix_code

# 【注意】填入你的真实 API Key
MY_API_KEY = "YOUR_DEEPSEEK_API_KEY"

print("===========================================")
print("🚀 喜洋洋全自动纠错 Agent 引擎 3.0 点火测试 🚀")
print("===========================================\n")

# 初始代码是一个输出 1 到 10 偶数的代码，但你写错了
buggy_code = "for i in range(10): print(i)" 

# 你的模糊要求
my_req = "我需要代码打印出 1 到 10 之间的所有偶数，每行一个。"

# 接收结果的变量名：final_clean_code
final_clean_code = auto_fix_code(buggy_code, MY_API_KEY, requirements=my_req)


print("\n===========================================")
print("🎉 最终产出的完美代码 🎉")
print("===========================================")
# 打印的变量名：也是 final_clean_code，这次绝对不会报错了
print(final_clean_code)