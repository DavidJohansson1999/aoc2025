with open('input.txt', 'r') as file:
    grid = []
    for line in file:
        row = []
        for char in line:
            if char == '\n':
                continue
            row.append(char)
        grid.append(row)

from functools import lru_cache

@lru_cache(None)
def leak(r,c):
    if r+1 >= len(grid):
        return 1
    
    r = r+1
    if grid[r][c] == '^':
        tot = 0
        dirs = [(0,-1), (0,1)]
        for d in dirs:
            dr, dc = r+d[0], c+d[1]
            if 0 < dr < len(grid) and 0 < dc < len(grid[0]):
                if grid[dr][dc] == '.':
                    tot += leak(dr,dc)
        return tot
    
    else:
        return leak(r,c)

for r in range(len(grid)):
    for c in range(len(grid[r])):
        if grid[r][c] == 'S':
            print(leak(r,c)+1)
