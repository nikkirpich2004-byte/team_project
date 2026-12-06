def gcd(a, b):
    """Найбільший спільний дільник (алгоритм Евкліда)."""
    while b:
        a, b = b, a % b
    return a


def is_palindrome(s):
    """Чи є рядок паліндромом."""
    s = str(s).lower()
    return s == s[::-1]
