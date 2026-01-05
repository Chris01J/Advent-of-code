from collections import defaultdict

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

    timelines = defaultdict(int)
    timelines[start_col] = 1

    for row in range(1, rows):
        new_timelines = defaultdict(int)

        for col, count in timelines.items():
            if grid[row][col] == '^':
                left_col = col - 1
                right_col = col + 1
                if 0 <= left_col < cols:
                    new_timelines[left_col] += count
                if 0 <= right_col < cols:
                    new_timelines[right_col] += count
            else:
                new_timelines[col] += count

        timelines = new_timelines

        if not timelines:
            break

    return sum(timelines.values())

if __name__ == "__main__":
    filename = 'day-7/input.txt'
    result = solution(filename)
    print(f"Number of distinct paths: {result}")