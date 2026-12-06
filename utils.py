def gcd(a, b):
    """Найбільший спільний дільник (алгоритм Евкліда)."""
    while b:
        a, b = b, a % b
    return a


def is_palindrome(s):
    """Чи є рядок паліндромом."""
    s = str(s).lower()
    return s == s[::-1]

def digit_sum(n):
    """Сума цифр числа."""
    return sum(int(c) for c in str(abs(n)))
