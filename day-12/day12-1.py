import sys

def parse_inputs(text):
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    lines = text.strip().split('\n')
    shapes, regions = {}, []
    i = 0

    while i < len(lines):
        line = lines[i].strip()
        if not line: i += 1; continue
        if 'x' in line: break
        if ':' in line and line.split(':')[0].isdigit():
            index = int(line.split(':')[0])
            shape_rows, i = [], i + 1

            while i < len(lines) and lines[i].strip() and ':' not in lines[i] and 'x' not in lines[i]:
                shape_rows.append(lines[i])
                i += 1
            shapes[index] = frozenset((r, c) for r, row in enumerate(shape_rows) for c, ch in enumerate(row) if ch == '#')

        else: i += 1

    while i < len(lines):
        line = lines[i].strip()
        if line and 'x' in line:
            parts = line.split(':')
            w, h = map(int, parts[0].strip().split('x'))
            counts = list(map(int, parts[1].strip().split()))
            regions.append((w, h, counts))
        i += 1

    return shapes, regions

def normalize(coords):
    min_r = min(r for r, c in coords)
    min_c = min(c for r, c in coords)
    return frozenset((r - min_r, c - min_c) for r, c in coords)

def all_orientations(coords):
    def rotate(c): return normalize(frozenset((col, -row) for row, col in c))
    def flip(c): return normalize(frozenset((row, -col) for row, col in c))

    orientations = set()
    current = normalize(coords)
    for _ in range(4):
        orientations.add(current)
        orientations.add(flip(current))
        current = rotate(current)
    return list(orientations) 

def can_fit_region(width, height, counts, shape_orientations, shapes):
    
    shapes_list, total_cells = [], 0
    for shape_index, count in enumerate(counts):
        for _ in range(count):
            shapes_list.append(shape_index)
            total_cells += len(shapes[shape_index])

    if total_cells > width * height or not shapes_list:
        return total_cells <= width * height
    
    placements = {}
    for shape_index in set(shapes_list):
        shape_placements = []
        for orient in shape_orientations[shape_index]:
            max_r, max_c = max(r for r, c in orient), max(c for r,c in orient)
            for sr in range(height - max_r):
                for sc in range(width - max_c):
                    mask = sum(1 << ((sr + r) * width +(sc + c)) for r, c in orient)
                    shape_placements.append(mask)
        placements[shape_index] = shape_placements

    shapes_list.sort(key=lambda x: len(placements[x]))
    shape_masks = [placements[s] for s in shapes_list]

    def solve(index, used):
        if index == len(shape_masks): return True
        for mask in shape_masks[index]:
            if not (used & mask) and solve(index + 1, used | mask):
                return True
            
        return False
    return solve(0,0)

def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else 'day-12/input.txt'
    with open(filename) as f:
        shapes, regions = parse_inputs(f.read())

    shape_orientations = {i: all_orientations(c) for i, c in shapes.items()}
    count = sum(1 for w, h, counts in regions
                if can_fit_region(w, h, counts, shape_orientations, shapes))
    
    print(count)


if __name__ == "__main__":
    main()