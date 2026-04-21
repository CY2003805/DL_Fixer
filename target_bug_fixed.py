def calc_factorial(n):
    if n == 0:
        return 1
    else:
        return n * calc_factorial(n-1)

print("5的阶乘是:", calc_factorial(5))