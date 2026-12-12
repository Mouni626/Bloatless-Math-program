def double_factorial(n):
    result = 1
    for i in range(n, 0, -2):
        result = result * i
    return result