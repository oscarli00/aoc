from collections import defaultdict, deque
import heapq
import time

DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def index(c: str):
    if c.islower():
        return ord(c)-ord("a")
    if c.isupper():
        return ord(c)-ord("A")
    raise Exception()


if __name__ == "__main__":
    start = time.perf_counter()

    with open("input2.txt") as f:
        grid = [list(line) for line in f.read().splitlines()]

    num_keys = 0
    starts = []
    adj = defaultdict(dict)
    for i, line in enumerate(grid):
        for j, c in enumerate(line):
            if c == "@":
                starts.append((i, j))
                c += str(len(starts))
            if c.islower():
                num_keys += 1
            if c != "." and c != "#":
                queue = deque()
                queue.append((i, j))
                visited = set()
                visited.add((i, j))
                dist = 0
                while len(queue) > 0:
                    size = len(queue)
                    for _ in range(size):
                        i1, j1 = queue.popleft()
                        c1 = grid[i1][j1]
                        if c1 not in (c, "@", ".", "#"):
                            adj[c][c1] = dist
                            continue
                        for (di, dj) in DIRS:
                            i2, j2 = i1+di, j1+dj
                            c2 = grid[i2][j2]
                            if c2 == "#" or (i2, j2) in visited:
                                continue
                            visited.add((i2, j2))
                            queue.append((i2, j2))
                    dist += 1

    TARGET = (1 << num_keys) - 1

    pq = [(0, ("@1", "@2", "@3", "@4"), 0)]  # (dist, pos, keys)
    visited = set()
    visited.add((("@1", "@2", "@3", "@4"), 0))  # (pos, keys)
    while len(pq) > 0:
        dist, pos, keys = heapq.heappop(pq)
        if keys == TARGET:
            print(dist)
            break
        for idx, c in enumerate(pos):
            for k, v in adj[c].items():
                next_pos, next_keys = list(pos), keys
                if k.islower():
                    next_keys = keys | 1 << index(k)
                elif k.isupper() and 1 << index(k) & keys == 0:
                    continue
                next_pos[idx] = k
                candidate = (tuple(next_pos), next_keys)
                if candidate not in visited:
                    visited.add(candidate)
                    heapq.heappush(pq, (dist+v,)+candidate)

    # takes about 7 seconds
    print(f"Elapsed time: {time.perf_counter()-start:.3f} seconds")
