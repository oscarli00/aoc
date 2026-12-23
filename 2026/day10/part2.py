from collections import deque
from heapq import heappop, heappush
import time

if __name__ == "__main__":
    start = time.perf_counter()

    DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]

    def oob(i, j, grid):
        return i < 0 or j < 0 or i >= len(grid) or j >= len(grid[0])

    def bfs(start, grid):
        queue = deque()
        visited = set()
        queue.append(start)
        visited.add(start)
        d = 0
        while queue:
            size = len(queue)
            for _ in range(size):
                i, j = queue.popleft()
                if grid[i][j] == "S":
                    # print(d)
                    return d
                for di, dj in DIRS:
                    i2, j2 = i + di, j + dj
                    if (
                        not oob(i2, j2, grid)
                        and grid[i2][j2] != "#"
                        and (i2, j2) not in visited
                    ):
                        visited.add((i2, j2))
                        queue.append((i2, j2))
            d += 1

    def solve(grid):
        robots = []
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "@":
                    robots.append((i, j))

        pq = []  # (f, d, robots)
        g = {}
        positions = robots.copy()
        h = [bfs(s, grid) for s in robots]
        heappush(pq, (max(h), 0, positions))
        g[tuple(positions)] = 0
        while pq:
            _, d, robots = heappop(pq)

            success = True
            for i, j in robots:
                if grid[i][j] != "S":
                    success = False
                    break
            if success:
                return d

            if d > g.get(tuple(robots), float("inf")):
                continue

            for di, dj in DIRS:
                positions = []
                for i, j in robots:
                    i2, j2 = i + di, j + dj
                    if not oob(i2, j2, grid) and grid[i2][j2] != "#":
                        positions.append((i2, j2))
                    else:
                        positions.append((i, j))
                positions = tuple(positions)
                if d + 1 < g.get(positions, float("inf")):
                    g[positions] = d + 1
                    f = d + 1 + max([bfs(s, grid) for s in positions])
                    heappush(pq, (f, d + 1, positions))

    ans = 1
    grid = []
    with open("input.txt") as f:
        for l in f.readlines():
            if l == "\n":
                ans *= solve(grid)
                # print(ans)
                grid.clear()
            else:
                grid.append(list(l.strip()))
    ans *= solve(grid)

    print(ans)

    print(f"Elapsed time: {time.perf_counter()-start:.3f} seconds") # 141 seconds
