# 这是一个计算阶乘的函数，但逻辑写错了，而且有个拼写错误
def calc_factorial(n):
    if n == 0:
        return 0 # 逻辑错误：0的阶乘应该是1
    else:
        return n * calc_factoria(n-1) # 拼写错误

print("5的阶乘是:", calc_factorial(5))