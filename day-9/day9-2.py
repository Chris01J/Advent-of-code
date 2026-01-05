import numpy as np

red_tiles = []
with open("day-9/input.txt") as f:
    for line in f:
        x, y = map(int, line.strip().split(","))
        red_tiles.append((x, y))

vertical_edges = []
horizontal_edges = []

for i in range(len(red_tiles)):
    p1 = red_tiles[i]
    p2 = red_tiles[(i + 1) % len(red_tiles)]
    x1, y1 = p1
    x2, y2 = p2

    if x1 == x2:
        vertical_edges.append((x1, min(y1, y2), max(y1, y2)))
    else:
        horizontal_edges.append((y1, min(x1, x2), max(x1, x2)))

min_y = min(p[1] for p in red_tiles)
max_y = max(p[1] for p in red_tiles)

row_min_x = np.full(max_y - min_y + 1, np.iinfo(np.int64).max, dtype=np.int64)
row_max_x = np.full(max_y - min_y + 1, np.iinfo(np.int64).min, dtype=np.int64)

for x, y_lo, y_hi in vertical_edges:
    y_indices = np.arange(y_lo - min_y, y_hi - min_y + 1)
    row_min_x[y_indices] = np.minimum(row_min_x[y_indices], x)
    row_max_x[y_indices] = np.maximum(row_max_x[y_indices], x)

for y, x_lo, x_hi in horizontal_edges:
    idx = y - min_y
    row_min_x[idx] = min(row_min_x[idx], x_lo)
    row_max_x[idx] = max(row_max_x[idx], x_hi)

def rectangle_fits(x1, y1, x2, y2):
    min_x, max_x = min(x1, x2), max(x1, x2)
    min_ry, max_ry = min(y1, y2), max(y1, y2)

    y_start = min_ry - min_y
    y_end = max_ry - min_y + 1

    if np.any(row_min_x[y_start:y_end] > min_x):
        return False
    if np.any(row_max_x[y_start:y_end] < max_x):
        return False
    return True


max_area = 0
best_pair = None

for i in range(len(red_tiles)):
    for j in range(i + 1, len(red_tiles)):
        x1, y1 = red_tiles[i]
        x2, y2 = red_tiles[j]

        if x1 == x2 or y1 == y2:
            continue
            
        area = (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1)

        if area > max_area:
            if rectangle_fits(x1, y1, x2, y2):
                max_area = area
                best_pair = (red_tiles[i], red_tiles[j])

print("Max area:", max_area)
print("Best pair:", best_pair)