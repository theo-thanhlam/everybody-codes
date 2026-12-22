with open("input.txt",'r') as file:
    notes = []
    for line in file:
        notes.append(line.split())


res = 0

for note in notes:
    points = {
        "1":0,
        "2":0,
        "3":0,
        "4":0, 
        "5":0,
        "6":0,
        "7":0,
        "8":0,
        "9":0
    }
    for com in note:
        left, sign, right = com[0],com[1], com[2]
        if sign == ">":
            points[left] += 1
            points[right] -= 1
        elif sign == "<":
            points[left] -= 1
            points[right] += 1
    value = "".join(sorted(points, key=points.get, reverse=True))
    res += int(value)

print(res)