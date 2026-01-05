
points = []
with open("day-9/input.txt") as f:
    for line in f:
        x, y = map(int, line.strip().split(","))
        points.append((x, y))


max_area = 0
for i in range(len(points)):
    for j in range(i + 1, len(points)):
        x1, y1 = points[i]
        x2, y2 = points[j]

        if x1 == x2 or y1 == y2:
            continue

        width = abs(x2 - x1) + 1
        height = abs(y2 - y1) + 1
        area = width * height

        if area > max_area:
            max_area = area

print(max_area)