cones = [int(cone) for cone in input().split(",")]
result = 0

for cone in cones:
    for i in range(3,100_000,2):
        required = i ** 2 -1 
        if required - cone >= 0 :
            result += required - cone
            break
print(result)