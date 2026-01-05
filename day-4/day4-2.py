
with open ("day-4/input.txt") as f:
    grid = [list(line.strip('\n')) for line in f]

rows = len(grid)
cols = len(grid[0])

directions = [(-1, -1), (-1, 0), (-1, 1),
              (0, -1),          (0, 1),
              (1, -1),  (1, 0),  (1, 1)]


def count_adjacent(e, c):

    adjacent = 0

    for dr, dc in directions:
        nr, nc = e + dr, c + dc

        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '@':
                adjacent += 1

    return adjacent

total_removed = 0

while True:
    to_remove = []
    for r in range(rows):
        for c in range(cols):
             if grid[r][c] == '@' and count_adjacent(r, c) < 4:
                 to_remove.append((r, c))

    if not to_remove:
        break

    for r, c in to_remove:
        grid[r][c] = '.'

    total_removed += len(to_remove)

print(total_removed)
             
