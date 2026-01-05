

with open ("day-5/input.txt") as f:
    content = f.read()

parts = content.strip().split("\n\n")
range_lines = parts[0].strip().split("\n")
ingredient_lines = parts[1].strip().split("\n")

ranges = []
for line in range_lines:
    start, end = map(int, line.split("-"))
    ranges.append((start, end))

ranges.sort()

merged = []
for start, end in ranges:
    if merged and start <= merged[-1][1] + 1:
        merged[-1] = (merged[-1][0], max(merged[-1][1], end))
    else:
        merged.append((start, end))

total = sum(end - start + 1 for start, end in merged)

print(total)