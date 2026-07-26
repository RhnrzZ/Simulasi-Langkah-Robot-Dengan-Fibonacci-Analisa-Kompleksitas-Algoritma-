#Tubes AKA

# Algoritma Iteratif
def menghitung_iteratif(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


# Algoritma Rekursif
def menghitung_rekursif(n):
    if n <= 1:
        return n
    return menghitung_rekursif(n - 1) + menghitung_rekursif(n - 2)

# Tambahan Algoritma Fibonacci Memoization(DP)
def memoization(n, memo=None):
    if memo is None:
        memo = {}

    if n <= 1:
        return n

    if n not in memo:
        memo[n] = memoization(n-1, memo) + memoization(n-2, memo)

    return memo[n]
