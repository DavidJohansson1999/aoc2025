import numpy
import re

coords = []
with open('input.txt', 'r') as file:
    for line in file:
        nums = re.findall(r'\d+', line)
        point = numpy.array((int(nums[0]), int(nums[1]), int(nums[2])))
        coords.append(point)

ranges = dict()
for i in range(len(coords)):
    for k in range(len(coords)):
        if i == k or (i,k) in ranges or (k,i) in ranges:
            continue
        ranges[(i,k)] = numpy.linalg.norm(coords[i]-coords[k])

longest = 0
circuits = []
while longest < len(coords):
    min_range = min(ranges.values())
    res = [k for k, v in ranges.items() if v == min_range]
    a,b = res[0][0], res[0][1]

    to_add = []
    for j in range(len(circuits)):
        if a in circuits[j] or b in circuits[j]:
            to_add.append(j)
    if not to_add:
        circuits.append(set([a,b]))
    elif len(to_add) == 1:
        circuits[to_add[0]].add(a)
        circuits[to_add[0]].add(b)
    else:
        to_remove = []
        newset = set()
        for n in to_add:
            newset |= circuits[n]
            to_remove.append(circuits[n])
        for t in to_remove:
            circuits.remove(t)
        circuits.append(newset)

    del ranges[res[0]]
    longest = max([len(k) for k in circuits])
    print(f"{longest}/{len(coords)}")

print(coords[a][0] * coords[b][0])