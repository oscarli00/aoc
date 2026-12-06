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

    corners = []
    for k, v in adj.items():
        if len(v) == 2:
            corners.append(k)
    assert len(corners) == 4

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

    for c in corners:
        bfs(c)

    length = min(
        dist[corners[0]][corners[1]],
        dist[corners[0]][corners[2]],
        dist[corners[0]][corners[3]],
    )

    mid = length // 2
    edges = []
    for k in adj.keys():
        cc = []
        for c in corners:
            if dist[c][k] == mid:
                cc.append(c)
        if len(cc) == 2:
            edges.append(k)
    assert len(edges) == 4

    for e in edges:
        bfs(e)

    for k in adj.keys():
        success = True
        for e in edges:
            if dist[e][k] != mid:
                success = False
                break
        if success:
            print(k)
