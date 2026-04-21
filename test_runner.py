from core_runner import run_code_safely

print("--- 测试 1：正常代码运行 ---")
good_code = """
print('Hello, 董事长！正常代码运行成功！')
"""
res1 = run_code_safely(good_code)
print(f"执行成功了吗?: {res1['success']}")
print(f"终端输出: {res1['stdout']}")

print("\n--- 测试 2：AI 写了报错代码 ---")
bad_code = """
x = 1 / 0
"""
res2 = run_code_safely(bad_code)
print(f"执行成功了吗?: {res2['success']}")
print(f"报错信息: \n{res2['stderr']}")

print("\n--- 测试 3：AI 写了死循环代码（测试熔断器） ---")
infinite_code = """
while True:
    pass
"""
res3 = run_code_safely(infinite_code, timeout=3)
print(f"执行成功了吗?: {res3['success']}")
print(f"熔断拦截信息: {res3['stderr']}")