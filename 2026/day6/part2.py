from collections import defaultdict, deque

if __name__ == "__main__":
    start = None
    adj = defaultdict(set)
    with open("input.txt") as f:
        for line in f.readlines():
            arr = line.strip().split("-")
            left = arr[0]
            right = arr[1].split(",")
            adj[left].update(right)
            for r in right:
                adj[r].add(left)

    dist = defaultdict(dict)

    def bfs(start):
        visited = set()
        queue = deque()
        queue.append(start)
        visited.add(start)
        d = 0
        while len(queue) > 0:
            size = len(queue)
            for _ in range(size):
                curr = queue.popleft()
                dist[start][curr] = d
                for next in adj[curr]:
                    if next not in visited:
                        queue.append(next)
                        visited.add(next)
            d += 1

    def getCandidates(coords, target):
        candidates = None
        for k, v in coords.items():
            d = dist[k][target]
            valid = set()
            for di in range(-d, d + 1):
                rem = d - abs(di)
                for dj in (rem, -rem):
                    assert abs(di) + abs(dj) == d
                    valid.add((v[0] + di, v[1] + dj))
            candidates = valid if candidates is None else candidates & valid
        return list(candidates)

    coords = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }
    for k in coords.keys():
        bfs(k)
    for target in adj.keys():
        if target in coords:
            continue
        candidates = getCandidates(coords, target)
        if len(candidates) == 1:
            bfs(target)
            coords[target] = candidates.pop()

            candidates = getCandidates(coords, "2026")
            if len(candidates) == 1:
                print(f"{candidates[0][0]},{candidates[0][1]}")
                break
