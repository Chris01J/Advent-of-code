from functools import cache

graph = {}
with open("day-11/input.txt") as f:
    for line in f:
        node, children = line.strip().split(': ')
        graph[node] = children.split()


@cache
def count_paths(start, end):

    if start == end:
        return 1
    if start  not in graph:
        return 0
    return sum(count_paths(child, end) for child in graph[start])


result = (count_paths('svr', 'dac') * count_paths('dac', 'fft') * count_paths('fft', 'out') +
            count_paths('svr', 'fft') * count_paths('fft', 'dac') * count_paths('dac', 'out'))

print(result)