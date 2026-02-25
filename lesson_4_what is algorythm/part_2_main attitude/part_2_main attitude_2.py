"""
ункция mystery()
Реализуйте функцию mystery(), которая принимает один аргумент:

n – целое число
(
0
≤
n
≤
1
0
3
)
(0≤n≤10
3
 )
Функция должна возвращать некоторый результат, зависящий от числа n, в соответствии с тестовыми данными.

Примечание. Все тестовые данные задачи предложены ниже. Дополнительных скрытых тестовых данных нет.

Тестовые данные 📝
Sample Input 1:

print(mystery(1))
Sample Output 1:

2
Sample Input 2:

print(mystery(2))
Sample Output 2:

4
Sample Input 3:

print(mystery(3))
Sample Output 3:

4
Sample Input 4:

print(mystery(4))
Sample Output 4:

6
Sample Input 5:

print(mystery(5))
Sample Output 5:

6
Sample Input 6:

print(mystery(0))
Sample Output 6:

2
Sample Input 7:

print(mystery(10))
Sample Output 7:

12
Sample Input 8:

print(mystery(100))
Sample Output 8:

102
Sample Input 9:

print(mystery(1000))
Sample Output 9:

1002
Sample Input 10:

print(mystery(999))
Sample Output 10:

1000
"""


def mystery(n):
    return 2 * (n // 2 + 1)