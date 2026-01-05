from collections import Counter

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    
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

print(f"Total pairs: {len(distances)}")

uf = UnionFind(n)
connections_made = 0

for dist_sq, i, j in distances:
    if connections_made >= 1000:
        break
    uf.union(i, j)
    connections_made += 1

print(f"Connections made: {connections_made}")

circuit_sizes = Counter(uf.find(i) for i in range(n))

largest = sorted(circuit_sizes.values(), reverse=True)[:3]
print(f"Largest three circuit sizes: {largest}")

result = largest[0] * largest[1] * largest[2]
print(f"Result (product of largest three sizes): {result}")