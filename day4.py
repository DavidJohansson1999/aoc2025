with open('input.txt', 'r') as file:
    grid = []
    i = 0
    for line in file:
        grid.append([])
        for char in line:
            if char == '\n':
                continue
            grid[i].append(char)
        i += 1
    
    total = 0
    while True:
        accessible = []
        dirs = [(1,0), (-1,0), (0,1), (0,-1), (1,1), (1,-1), (-1,1), (-1,-1)]
        for r in range(len(grid)):
            for c in range(len(grid[r])):
                if grid[r][c] == '@':
                    adj = 0
                    for d in dirs:
                        nr, nc = r+d[0], c+d[1]
                        if 0 <= nr < len(grid) and 0 <= nc < len(grid[r]):
                            if grid[nr][nc] == '@':
                                adj += 1
                    if adj < 4:
                        accessible.append((r,c))
        for r,c in accessible:
            grid[r][c] = '.'
        
        if len(accessible) == 0:
            break
        total += len(accessible)

    print(total)