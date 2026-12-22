cones = [int(cone) for cone in input().split(",")]
result = 0

for cone in cones:
    for i in range(3,100_000):
        required = 4*i - 4 #perimeter - 4 corners
        if required - cone >= 0:
            result += required - cone
            break
print(result)