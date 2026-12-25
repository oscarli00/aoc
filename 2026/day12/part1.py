from collections import deque
from functools import cache
from heapq import heappop, heappush

if __name__ == "__main__":

    recursive = {}
    mundane = {}
    N = -1
    with open("input.txt") as f:
        while True:
            line = f.readline().strip()
            if not line:
                break
            room = line.split('m "')[1].split('":')[0]
            f.readline()
            r_grid = []
            while True:
                line = f.readline().strip()
                if not line:
                    break
                N = len(line)
                r_grid.append(list(line))
            recursive[room] = r_grid
            m_grid = []
            while True:
                line = f.readline().strip()
                if not line:
                    break
                m_grid.append(list(line))
            mundane[room] = m_grid
            f.readline()

    DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]

    EXITS = [(0, N // 2), (N // 2, N - 1), (N - 1, N // 2), (N // 2, 0)]

    def oob(i, j):
        return i < 0 or j < 0 or i >= N or j >= N

    @cache
    def mundane_dist(room, start, target):
        grid = mundane[room]
        assert grid[start[0]][start[1]] == "." and start in EXITS and target in EXITS

        d = 0
        queue = deque()
        visited = set()
        queue.append(start)
        visited.add(start)
        while queue:
            size = len(queue)
            for _ in range(size):
                curr = queue.popleft()
                if curr == target:
                    return d
                i, j = curr
                for di, dj in DIRS:
                    if (
                        oob(i + di, j + dj)
                        or grid[i + di][j + dj] == "#"
                        or (i + di, j + dj) in visited
                    ):
                        continue
                    queue.append((i + di, j + dj))
                    visited.add((i + di, j + dj))
            d += 1

        return float("inf")

    @cache
    def recursive_dist(room, start, target, depth):
        if depth == 0:
            return mundane_dist(room, start, target)
        grid = recursive[room]
        pq = []
        visited = set()
        prev = (
            start[0] + DIRS[EXITS.index(start)][0],
            start[1] + DIRS[EXITS.index(start)][1],
        )
        heappush(pq, (0, prev, start))
        visited.add((prev, start))
        while pq:
            d, prev, curr = heappop(pq)
            i, j = curr
            prev_dir = prev[0] - i, prev[1] - j
            if curr == target:
                target_dir = DIRS[EXITS.index(target)]
                return d + recursive_dist(
                    grid[i][j],
                    EXITS[DIRS.index(prev_dir)],
                    EXITS[DIRS.index(target_dir)],
                    depth - 1,
                )

            for di, dj in DIRS:
                if (
                    oob(i + di, j + dj)
                    or (
                        (i, j),
                        (
                            i + di,
                            j + dj,
                        ),
                    )
                    in visited
                ):
                    continue
                visited.add(((i, j), (i + di, j + dj)))
                md = 1 + recursive_dist(
                    grid[i][j],
                    EXITS[DIRS.index(prev_dir)],
                    EXITS[DIRS.index((di, dj))],
                    depth - 1,
                )
                if md != float("inf"):
                    heappush(pq, (d + md, curr, (i + di, j + dj)))
        return float("inf")

    print(recursive_dist("T", (N // 2, 0), (N // 2, N - 1), 9))
