n = int(input())
cubes = []
volume = 1
while volume**3 <= n:
    cubes.append(volume**3)
    volume += 1
print(' '.join(map(str, cubes)))
