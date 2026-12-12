def superfactorial(n):
    result = 1
    def factorial(h):
        sultan = 1
        for fahh in range(h, 0, -1):
            sultan = sultan * fahh
        return sultan
    for i in range(n, 0, -1):
        result = result * factorial(i)
    return result