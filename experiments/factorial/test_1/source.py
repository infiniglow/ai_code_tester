def factorial(n):
    if n < 0:
        raise ValueError("Число должно быть неотрицательным")

    result = 1

    for i in range(1, n + 1):
        result *= i

    return result
