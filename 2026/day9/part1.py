if __name__ == "__main__":
    grid = []
    with open("input.txt") as f:
        for l in f.readlines():
            grid.append(list(l.strip()))

    DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]

    def isObstructed(start, target):
        i, j = start
        i2, j2 = target
        if (
            i2 < 0
            or j2 < 0
            or i2 >= len(grid)
            or j2 >= len(grid[0])
            or grid[i2][j2] == "#"
        ):
            return True
        di, dj = i - i2, j - j2
        if (di, dj) == (-1, 0):
            return grid[i2][j2] in ("F", "-", "7")
        if (di, dj) == (0, 1):
            return grid[i2][j2] in ("7", "|", "J")
        if (di, dj) == (1, 0):
            return grid[i2][j2] in ("-", "J", "L")
        if (di, dj) == (0, -1):
            return grid[i2][j2] in ("F", "L", "|")

    def isConnected(start, target):
        i, j = start
        i2, j2 = target
        if (
            i2 < 0
            or j2 < 0
            or i2 >= len(grid)
            or j2 >= len(grid[0])
            or grid[i2][j2] == "#"
        ):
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

    while True:
        updates = 0
        next = []
        for i in range(len(grid)):
            next.append([])
            for j in range(len(grid[0])):
                c = grid[i][j]
                if grid[i][j] == ".":
                    obs = []
                    conns = []
                    for di, dj in DIRS:
                        if isObstructed((i, j), (i + di, j + dj)):
                            obs.append(0)
                        else:
                            obs.append(1)
                        if isConnected((i, j), (i + di, j + dj)):
                            conns.append(1)
                        else:
                            conns.append(0)

                    for quad in [obs, conns]:
                        if sum(quad) == 2:
                            if quad[0] == 1 and quad[1] == 1:
                                c = "L"
                            if quad[0] == 1 and quad[2] == 1:
                                c = "|"
                            if quad[0] == 1 and quad[3] == 1:
                                c = "J"
                            if quad[1] == 1 and quad[2] == 1:
                                c = "F"
                            if quad[1] == 1 and quad[3] == 1:
                                c = "-"
                            if quad[2] == 1 and quad[3] == 1:
                                c = "7"
                            updates += 1
                            break

                next[i].append(c)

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
        for j in range(len(grid[0])):
            c = grid[i][j]
            if c in (".", "#"):
                continue
            ans += TIMES[c] * (1 + i + 1000 * j)
    print(ans)
