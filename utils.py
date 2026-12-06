def gcd(a, b):
    """Найбільший спільний дільник (алгоритм Евкліда)."""
    while b:
        a, b = b, a % b
    return a

