from collections import defaultdict, deque

if __name__ == "__main__":
    instructions = {}
    with open("input.txt") as f:
        for l in f.readlines():
            id, desc = l.strip().split(" is ")
            instructions[id] = desc

    visited = {}

    def dfs(id):
        if id in visited:
            return visited[id]
        ins = instructions[id]
        if ins.startswith("at "):
            x, y = [int(n) for n in ins[3:].split(",")]
            visited[id] = (x, y)
        elif ins.startswith("between"):
            a, b = ins[8:].split(" and ")
            aPos, bPos = dfs(a), dfs(b)
            x1, x2, y1, y2 = aPos[0], bPos[0], aPos[1], bPos[1]
            visited[id] = ((x1 + x2) // 2, (y1 + y2) // 2)
        elif ins.startswith("-") or ins.startswith("+"):
            diff, c = ins.split(" from ")
            cPos = dfs(c)
            dx, dy = [int(n) for n in diff.split(",")]
            visited[id] = (cPos[0] + dx, cPos[1] + dy)
        return visited[id]

    pos = dfs("SHOVEL")
    print(f"{pos[0]},{pos[1]}")