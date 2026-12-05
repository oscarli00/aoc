import time

if __name__ == "__main__":
    start = time.perf_counter()

    grid = []
    with open("input.txt") as f:
        for line in f.readlines():
            grid.append(list(line.strip()))

    n = len(grid)
    ans = 0
    for i in range(n):
        for j in range(n):
            if grid[i][j] != "#":
                continue

            for k in range(1, n):
                for l in range(n):
                    if i + l + k >= n or j + k >= n or j - l < 0:
                        continue
                    if (
                        grid[i + l][j + k] == "#"
                        and grid[i + k][j - l] == "#"
                        and grid[i + l + k][j + k - l] == "#"
                    ):
                        ans += 1

    print(ans)

    print(f"Elapsed time: {time.perf_counter()-start:.3f} seconds")
