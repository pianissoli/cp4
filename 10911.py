from collections import defaultdict
import math

n = int(input())

points: list[tuple[int, int]] = []
for i in range(n):
    l = input()
    s = l.split()
    points.append((int(s[0]), int(s[1])))

dists = defaultdict(dict)
for idx, p in enumerate(points):
    for j in range(len(points)):
        if j >= len(points):
            continue
        p2 = points[j]
        if p == p2:
            continue
        key2 = f"{p2[0]}{p2[1]}"
        dist = math.sqrt((p[0] - p2[0])**2 + (p[1] - p2[1])**2)
        dists[f"{p[0]}{p[1]}"].update({key2: dist})

costs = []
for k, v in dists.items():
    for k2, v2 in dists.items():
        if k == k2:
            continue
        del v2[k]
        c = list(v2.values())
        print (c)
        for j in c:
            if j in costs:
                continue
            costs.append(j)
asc_values = sorted(costs)
min_values = asc_values[:int(n/2)]
print(sum(min_values))
