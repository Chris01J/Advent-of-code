from collections import Counter

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.num_curcuits = n
    
    def find(self, u):
        if self.parent[u] != u:
            self.parent[u] = self.find(self.parent[u])
        return self.parent[u]
    
    def union(self, u, v):
        pu, pv = self.find(u), self.find(v)
        if pu == pv:
            return False
        if self.rank[pu] < self.rank[pv]:
            pu, pv  = pv, pu
        self.parent[pv] = pu
        if self.rank[pu] == self.rank[pv]:
            self.rank[pu] += 1
        self.num_curcuits -= 1
        return True
    
with open('day-8/input.txt') as f:
    boxes = [tuple(map(int,line.strip().split(','))) for line in f]

n = len(boxes)
print(f"Total boxes: {n}")

distances = []
for i in range(n):
    for j in range(i + 1, n):
        dx = abs(boxes[i][0] - boxes[j][0])
        dy = abs(boxes[i][1] - boxes[j][1])
        dz = abs(boxes[i][2] - boxes[j][2])
        dist_sq = dx * dx + dy * dy + dz * dz
        distances.append((dist_sq, i, j))

distances.sort()

uf = UnionFind(n)

for dist_sq, i, j in distances:
    if uf.union(i, j):
        if uf.num_curcuits == 1:
            print(f"Final connection between:")
            print(f"  Box {i}: {boxes[i]}")
            print(f"  Box {j}: {boxes[j]}")
            print(f"X coordinates: {boxes[i][0]} and {boxes[j][0]}")
            result = boxes[i][0] * boxes[j][0]
            print(f"Answer: {result}")
            break