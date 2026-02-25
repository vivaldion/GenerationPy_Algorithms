"""Функция polynomial_product() 🌶️
Реализуйте функцию polynomial_product(), которая принимает два аргумента в следующем порядке:

p1 – кортеж целых чисел: коэффициентов многочлена от старшего к младшему
(
1
≤
l
e
n
(
p
1
)
≤
20
,
p
1
[
0
]
≠
0
)
(1≤len(p
1
​
 )≤20,p
1
​
 [0]

=0)
p2 – кортеж целых чисел: коэффициентов многочлена от старшего к младшему
(
1
≤
l
e
n
(
p
2
)
≤
20
,
p
2
[
0
]
≠
0
)
(1≤len(p
2
​
 )≤20,p
2
​
 [0]

=0)
Функция должна возвращать кортеж целых чисел, представляющих коэффициенты многочлена p1 * p2 от старшего к младшему."""


def polynomial_product(coeffs1, coeffs2):
    result = [0] * (len(coeffs1) + len(coeffs2) - 1)

    for i in range(len(coeffs1)):
        for j in range(len(coeffs2)):
            result[i + j] += coeffs1[i] * coeffs2[j]

    return tuple(result)