if __name__ == "__main__":
    grid = []
    with open("input.txt") as f:
        for l in f.readlines():
            grid.append(list(l.strip()))

    DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]

    while True:
        updates = 0
        next = []
        for i in range(len(grid)):
            next.append([])
            for j in range(len(grid[0])):
                c = grid[i][j]
                if grid[i][j] == ".":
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

                    if len(valid) == 1:
                        c = valid.pop()
                        updates += 1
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
