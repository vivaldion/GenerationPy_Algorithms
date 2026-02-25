"""Функция is_power_of_four()
Реализуйте функцию is_power_of_four(), которая принимает один аргумент:

n – целое число
(
1
≤
n
≤
1
0
1000
)
(1≤n≤10
1000
 )
Функция должна возвращать значение True, если число n является точной степенью числа 4, или False в противном случае."""



from math import log

def is_power_of_four(n: int)-> bool:
    return log(n, 4).is_integer()