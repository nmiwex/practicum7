from math import floor, sqrt
n = int(input('Введите число: '))
if sqrt(n) - floor(sqrt(n)) == 0:
    print('число является полным квадратом')
else:
    while sqrt(n) - floor(sqrt(n)) != 0:
        n = int(input('Введите другое число: '))
        if sqrt(n) - floor(sqrt(n)) == 0:
            print('число является полным квадратом')