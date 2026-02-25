"""
Функция swap_digits()
Реализуйте функцию swap_digits(), которая принимает один аргумент:

n – целое число
(
100
≤
n
≤
999
)
(100≤n≤999)

Функция должна возвращать число, полученное в результате перестановки местами первой и последней цифр числа n.
"""

from math import log, floor

def swap_digits(n):
    digits = floor(log(n, 10)) + 1
    last = n % 10
    first = n // (10** (digits-1))
    middle = (n % (10 ** (digits - 1))) // 10
    new =  last * 10**(digits-1) + middle * 10 + first
    return new