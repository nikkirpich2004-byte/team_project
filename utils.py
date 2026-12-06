def factorial(n):
    """Факторіал числа n."""
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def is_power_of_five(n):
    """Чи є число n степенем п'ятірки."""
    if n < 1:
        return False
    while n % 5 == 0:
        n //= 5
    return n == 1
