

with open ("day-4/input.txt") as f:
    grid = [line.strip('\n') for line in f]

rows = len(grid)
cols = len(grid[0])

directions = [(-1, -1), (-1, 0), (-1, 1),
              (0, -1),          (0, 1),
              (1, -1),  (1, 0),  (1, 1)]

count = 0

for r in range(rows):
    for c in range(cols):
        if grid[r][c] == '@':
            adjacent = 0
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '@':
                        adjacent += 1

            if adjacent < 4:
                count += 1

print(count)