"""Функция polynomial_creator() 🌶️
Реализуйте функцию polynomial_creator(), которая принимает один аргумент:

p – кортеж целых чисел: коэффициентов многочлена от старшего к младшему
(
1
≤
l
e
n
(
p
)
≤
20
,
p
[
0
]
≠
0
)
(1≤len(p)≤20,p[0]

=0)
Функция должна возвращать функцию, которая принимает на вход число n и возвращает значение многочлена p в точке n."""
def polynomial_creator(coeffs):

    def polynomial(x):
        res = coeffs[0]
        for i in range(1, len(coeffs)):
            res = res * x + coeffs[i]
        return res

    return polynomial