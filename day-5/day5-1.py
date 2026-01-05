

with open ("day-5/input.txt") as f:
    content = f.read()

parts = content.strip().split("\n\n")
range_lines = parts[0].strip().split("\n")
ingredient_lines = parts[1].strip().split("\n")

ranges = []
for line in range_lines:
    start, end = map(int, line.split("-"))
    ranges.append((start, end))

ingredients = [int(line) for line in ingredient_lines]

fresh_count = 0
for ingredient in ingredients:
    for start, end in ranges:
        if start <= ingredient <= end:
            fresh_count += 1
            break

        
print(fresh_count)