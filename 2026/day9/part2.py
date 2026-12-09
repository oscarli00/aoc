from collections import deque
import sys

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

    CONNECTED = {
        "|": [(-1, 0), (1, 0)],
        "-": [(0, -1), (0, 1)],
        "F": [(0, 1), (1, 0)],
        "7": [(0, -1), (1, 0)],
        "L": [(-1, 0), (0, 1)],
        "J": [(-1, 0), (0, -1)],
    }

    # parent = {}
    # size = {}
    # history = []  # Stack of (child, old_parent_size)

    # def find(x):
    #     parent.setdefault(x, x)
    #     size.setdefault(x, 1)
    #     while parent[x] != x:
    #         x = parent[x]  # No path compression
    #     return x

    # def union(x, y):
    #     root_x, root_y = find(x), find(y)
    #     if root_x == root_y:
    #         history.append(None)  # Record no-op for accurate undo
    #         return False

    #     # Attach smaller tree under larger tree
    #     if size[root_x] < size[root_y]:
    #         root_x, root_y = root_y, root_x

    #     history.append((root_y, size[root_x]))
    #     parent[root_y] = root_x
    #     size[root_x] += size[root_y]
    #     return True

    # def undo():
    #     record = history.pop()
    #     if record is not None:
    #         child, _ = record
    #         size[parent[child]] -= size[child]
    #         parent[child] = child

    def dfs(current, target, visited):
        if current == target:
            return True
        i, j = current
        if (
            i < 0
            or i == len(grid)
            or j < 0
            or j == len(grid[0])
            or grid[i][j] in (".", "#")
        ):
            return False
        if current in visited:
            return False
        visited.add(current)
        di1, dj1 = CONNECTED[grid[i][j]][0]
        di2, dj2 = CONNECTED[grid[i][j]][1]
        return dfs((i + di1, j + dj1), target, visited) or dfs(
            (i + di2, j + dj2), target, visited
        )

    def isLoop(start, target):
        queue = deque()
        visited = set()
        queue.append(start)
        # visited.add(start)
        while len(queue) > 0:
            curr = queue.popleft()
            if curr == target:
                return True
            i, j = curr
            if (
                i < 0
                or i == len(grid)
                or j < 0
                or j == len(grid[0])
                or grid[i][j] in (".", "#")
                or curr in visited
            ):
                continue
            visited.add(curr)
            di1, dj1 = CONNECTED[grid[i][j]][0]
            di2, dj2 = CONNECTED[grid[i][j]][1]
            queue.append((i + di1, j + dj1))
            queue.append((i + di2, j + dj2))

        return False

    rem = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            c = grid[i][j]
            if c == ".":
                rem += 1
            # if c in ("|", "F", "7") and grid[i + 1][j] != ".":
            #     union((i, j), (i + 1, j))
            # if c in ("-", "F", "L") and grid[i][j + 1] != ".":
            #     union((i, j), (i, j + 1))

    def backtrack(x, rem):
        while True:
            i, j = x // len(grid[0]), x % len(grid[0])
            if i == len(grid):
                return True
            if grid[i][j] == ".":
                break
            x += 1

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
                if j2 == len(grid[0]) or grid[i][j2] in ("#", "|", "F", "L"):
                    valid &= {"|", "7", "J"}
                if j2 < len(grid[0]) and grid[i][j2] in ("-", "7", "J"):
                    valid &= {"-", "F", "L"}
        # print(i, j, valid) if i == 1 and j == 5 else None

        assert grid[i][j] == "."
        for v in valid:
            di1, dj1 = CONNECTED[v][0]
            di2, dj2 = CONNECTED[v][1]
            if isLoop((i + di1, j + dj1), (i + di2, j + dj2)) and rem > 1:
                continue
            grid[i][j] = v
            # union((i, j), (i + di1, j + dj1))
            # union((i, j), (i + di2, j + dj2))
            if backtrack(x + 1, rem - 1):
                return True
            grid[i][j] = "."
            # undo()
            # undo()

        # print(i, j)
        return False

    sys.setrecursionlimit(5000)
    assert backtrack(0, rem)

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
        print("".join(grid[i]))
        for j in range(len(grid[0])):
            c = grid[i][j]
            if c in (".", "#"):
                continue
            ans += TIMES[c] * (1 + i + 1000 * j)
    print(ans)
    # 7925609561 too low
