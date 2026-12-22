cones = [int(cone) for cone in input().split(",")]
result = 0

for cone in cones:
    for i in range(1_000_000):
        if i ** 2 - cone >= 0:
            result += i** 2 - cone
            break
print(result)