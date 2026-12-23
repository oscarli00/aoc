import time

if __name__ == "__main__":
    start = time.perf_counter()

    grid = []
    with open("input.txt") as f:
        for l in f.readlines():
            grid.append(list(l.strip()))

    DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]

    CONNECTED = {
        "|": [(-1, 0), (1, 0)],
        "-": [(0, -1), (0, 1)],
        "F": [(0, 1), (1, 0)],
        "7": [(0, -1), (1, 0)],
        "L": [(-1, 0), (0, 1)],
        "J": [(-1, 0), (0, -1)],
    }

    def oob(i, j):
        return i < 0 or j < 0 or i >= len(grid) or j >= len(grid[0])

    def isConnected(start, target):
        i, j = start
        i2, j2 = target
        if oob(i2, j2) or grid[i2][j2] == "#":
            return False
        di, dj = i - i2, j - j2
        if (di, dj) == (-1, 0):
            return grid[i2][j2] in ("L", "|", "J")
        if (di, dj) == (0, 1):
            return grid[i2][j2] in ("-", "F", "L")
        if (di, dj) == (1, 0):
            return grid[i2][j2] in ("7", "|", "F")
        if (di, dj) == (0, -1):
            return grid[i2][j2] in ("-", "J", "7")
        raise Exception()

    def calculateValid(i, j, grid):
        valid = {"|", "-", "F", "7", "L", "J"}
        for di, dj in DIRS:
            i2, j2 = i + di, j + dj
            if i2 < i:
                if i2 < 0 or grid[i2][j] in ("#", "-", "L", "J"):
                    valid &= {"-", "F", "7"}
                if i2 >= 0 and grid[i2][j] in ("|", "F", "7"):
                    valid &= {"|", "L", "J"}
            if i2 > i:
                if i2 == len(grid) or grid[i2][j] in ("#", "-", "F", "7"):
                    valid &= {"-", "L", "J"}
                if i2 < len(grid) and grid[i2][j] in ("|", "L", "J"):
                    valid &= {"|", "F", "7"}
            if j2 < j:
                if j2 < 0 or grid[i][j2] in ("#", "|", "J", "7"):
                    valid &= {"|", "F", "L"}
                if j2 < len(grid[0]) and grid[i][j2] in ("-", "F", "L"):
                    valid &= {"-", "J", "7"}
            if j2 > j:
                if j2 == len(grid[0]) or grid[i][j2] in (
                    "#",
                    "|",
                    "F",
                    "L",
                ):
                    valid &= {"|", "7", "J"}
                if j2 < len(grid[0]) and grid[i][j2] in ("-", "7", "J"):
                    valid &= {"-", "F", "L"}
        return valid

    while True:
        updates = 0
        next = []
        for i in range(len(grid)):
            next.append([])
            for j in range(len(grid[0])):
                c = grid[i][j]
                if c == ".":
                    valid = calculateValid(i, j, grid)
                    if len(valid) == 1:
                        c = valid.pop()
                        updates += 1
                next[i].append(c)

        if updates == 0:
            tunnels = {}
            for i in range(len(grid)):
                for j in range(len(grid[0])):
                    if grid[i][j] != ".":
                        continue
                    for di, dj in DIRS:
                        if (not oob(i + di, j + dj)) and isConnected(
                            (i, j), (i + di, j + dj)
                        ):
                            ip, jp = i, j
                            ic, jc = i + di, j + dj
                            while grid[ic][jc] != ".":
                                connection = CONNECTED[grid[ic][jc]].copy()
                                connection.remove((ip - ic, jp - jc))
                                ip, jp = ic, jc
                                ic, jc = ic + connection[0][0], jc + connection[0][1]
                            tunnels[(i, j)] = (ic, jc)
                            break

            for k, v in tunnels.items():
                i, j = k
                ci, cj = v[0] - k[0], v[1] - k[1]
                if (ci, cj) in DIRS:
                    prev = grid[v[0]][v[1]]
                    grid[v[0]][v[1]] = "#"
                    valid = calculateValid(i, j, grid)
                    if len(valid) == 1:
                        updates += 1
                        next[i][j] = valid.pop()
                    grid[v[0]][v[1]] = prev

            if updates == 0:
                break

        grid = next

    TIMES = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }
    ans = 0
    for i in range(len(grid)):
        # print("".join(grid[i]))
        for j in range(len(grid[0])):
            c = grid[i][j]
            if c in (".", "#"):
                continue
            ans += TIMES[c] * (1 + i + 1000 * j)
    print(ans)
    
    print(f"Elapsed time: {time.perf_counter()-start:.3f} seconds")
