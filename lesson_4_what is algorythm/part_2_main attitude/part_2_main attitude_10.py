"""
Функция avg_values()
Реализуйте функцию avg_values(), которая принимает один аргумент:

nums – список целых чисел
(
0
≤
l
e
n
(
n
u
m
s
)
≤
1
0
3
)
(0≤len(nums)≤10
3
 )
Функция должна возвращать список чисел, в котором на i-ой по счету позиции находится среднее арифметическое i первых элементов списка nums.
"""
from decimal import Decimal

def avg_values(nums):
    lst = []
    for i in range(len(nums)):
        lst.append(sum(nums[0:i+1]) / (i+ 1))
    return  lst


print(avg_values([10, 20, 30, 40, 50]))