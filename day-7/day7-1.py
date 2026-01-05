
def solution(filename):

    with open(filename, 'r') as f:
        grid = [list(line.rstrip('\n')) for line in f]
    
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0


    start_col = None
    for col in range(cols):
        if grid[0][col] == 'S':
            start_col = col
            break
    

    active_beams = {start_col}
    split_count = 0

    for row in range(1, rows):
        new_beam = set()

        for col in active_beams:
            if grid[row][col] == '^':
                split_count += 1
                left_col = col - 1
                right_col = col + 1

                if 0 <= left_col < cols:
                    new_beam.add(left_col)
                if 0 <= right_col < cols:
                    new_beam.add(right_col)
            else:
                new_beam.add(col)
        
        active_beams = new_beam

        if not active_beams:
            break
    return split_count

if __name__ == "__main__":
    filename = 'day-7/input.txt'
    result = solution(filename)
    print(f"Number of splits: {result}")