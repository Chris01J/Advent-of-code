from functools import cache

graph = {}
with open("day-11/input.txt") as f:
    for line in f:
        node, children = line.strip().split(': ')
        graph[node] = children.split()


@cache
def count_paths(node):

    if node == "out":
        return 1
    if node  not in graph:
        return 0
    return sum(count_paths(child) for child in graph[node])

print(count_paths("you"))