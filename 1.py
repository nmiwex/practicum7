n = 100
numbers = []
while n < 1000:
    if n % 17 == 0:
        numbers.append(n)
    n += 1
print(' '.join(map(str, numbers)))
print(len(numbers))