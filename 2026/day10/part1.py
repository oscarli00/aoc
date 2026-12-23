from collections import deque

if __name__ == "__main__":
    DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]

    def oob(i, j, grid):
        return i < 0 or j < 0 or i >= len(grid) or j >= len(grid[0])

    def bfs(start, grid):
        queue = deque()
        visited = set()
        queue.append(start)
        visited.add(start)
        d = 0
        while len(queue) > 0:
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
        starts = []
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "@":
                    starts.append((i, j))

        ans = 0
        for s in starts:
            ans += bfs(s, grid)

        return ans

    ans = 1
    grid = []
    with open("input.txt") as f:
        for l in f.readlines():
            if l == "\n":
                ans *= solve(grid)
                grid.clear()
            else:
                grid.append(list(l.strip()))
    ans *= solve(grid)

    print(ans)
