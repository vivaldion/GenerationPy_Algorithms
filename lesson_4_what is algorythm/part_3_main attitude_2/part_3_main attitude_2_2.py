"""
Функция one_truth()
Реализуйте функцию one_truth(), которая принимает один аргумент:

flags – список, состоящий из значений True и/или False
(
1
≤
l
e
n
(
f
l
a
g
s
)
≤
1
0
3
)
(1≤len(flags)≤10
3
 )
Функция должна возвращать значение True, если в списке flags содержится ровно одно значение True. В противном случае функция должна вернуть значение False.
"""


def one_truth(flags):
    return any(flags := iter(flags)) and not any(flags)