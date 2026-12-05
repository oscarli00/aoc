if __name__ == "__main__":
    grid = []
    with open("input.txt") as f:
        for line in f.readlines():
            grid.append(list(line.strip()))

    ans = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] != "#":
                continue

            maxWidth = min(len(grid) - i, len(grid[0]) - j)
            for k in range(1, maxWidth):
                if (
                    grid[i][j + k] == "#"
                    and grid[i + k][j] == "#"
                    and grid[i + k][j + k] == "#"
                ):
                    ans += 1

    print(ans)
