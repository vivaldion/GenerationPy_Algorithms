"""
Функция mystery()
Реализуйте функцию mystery(), которая принимает один аргумент:

n – целое число
(
0
≤
n
≤
1
0
4
)
(0≤n≤10
4
 )
Функция должна возвращать некоторый результат, зависящий от числа n, в соответствии с тестовыми данными.

Примечание. Все тестовые данные задачи предложены ниже. Дополнительных скрытых тестовых данных нет.

Тестовые данные 📝
Sample Input 1:

print(mystery(0))
Sample Output 1:

1
Sample Input 2:

print(mystery(1))
Sample Output 2:

0
Sample Input 3:

print(mystery(10))
Sample Output 3:

1
Sample Input 4:

print(mystery(18))
Sample Output 4:

2
Sample Input 5:

print(mystery(80))
Sample Output 5:

3
Sample Input 6:

print(mystery(90))
Sample Output 6:

2
Sample Input 7:

print(mystery(13))
Sample Output 7:

0
Sample Input 8:

print(mystery(134))
Sample Output 8:

0
Sample Input 9:

print(mystery(1346))
Sample Output 9:

1
Sample Input 10:

print(mystery(888))
Sample Output 10:

6
Sample Input 11:

print(mystery(1000))
Sample Output 11:

3
Sample Input 12:

print(mystery(2222))
Sample Output 12:

0
Sample Input 13:

print(mystery(8888))
Sample Output 13:

8
Sample Input 14:

print(mystery(9999))
Sample Output 14:

4
Sample Input 15:

print(mystery(10000))
Sample Output 15:

4
Напишите программ
"""
from math import log10, floor

def mystery(n):
    d = {0: 1, 6: 1, 8: 2, 9: 1, 1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 7: 0}
    res = 0
    if n == 0:
        return 1
    while n > 0:
        i = n % 10
        res += d[i]
        n //= 10
    return res
