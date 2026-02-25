"""Функция longest_substring_without_vowels()
Реализуйте функцию longest_substring_without_vowels(), которая принимает один аргумент:

s – строка, состоящая из строчных английских букв
(
1
≤
l
e
n
(
s
)
≤
1
0
3
)
(1≤len(s)≤10
3
 )
Функция должна находить в строке s самую длинную подстроку, в которой нет гласных букв. Возвращаемое значение функции – длина найденной подстроки.

Примечание 1. Подстрока – это строка, состоящая из любого количества последовательных символов другой строки. Например, подстроками строки gcd являются строки g, c, d, gc, cd и gcd.

Примечание 2. Список всех строчных английских гласных букв:

['a', 'e', 'i', 'o', 'u']"""


def longest_substring_without_vowels(s):
    vowels = set('aeiou')
    subs = ''.join([' ' if c in vowels else c for c in s]).split()
    if subs:
        return max(len(stri) for stri in subs)
    else:
        return 0

print(longest_substring_without_vowels('aeiou'))