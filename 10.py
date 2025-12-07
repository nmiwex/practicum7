baseTemperature = float(input())
temperature = 1
count = -1
while temperature != 0:
    temperature = float(input())
    if temperature < baseTemperature:
        count += 1
    baseTemperature = temperature
print(count)
