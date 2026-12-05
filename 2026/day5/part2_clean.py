from collections import deque
from functools import partial

if __name__ == "__main__":
    with open("input.txt") as f:
        line = f.readline().strip()

    funcs = []
    buttons = line.split(" ")
    for button in buttons:
        b = button[1:-1]
        if b == "oct":
            funcs.append(lambda x: f"{int(x):o}")
        elif b == "bksp":
            funcs.append(lambda x: x[:-1] if len(x) > 1 else "0")
        elif b.startswith("*"):
            funcs.append(lambda x, b=b: str(int(x) * int(b[1:])))
        elif b.startswith("/"):
            funcs.append(lambda x, b=b: str(int(x) // int(b[1:])))
        elif "->" in b:
            funcs.append(lambda x, b=b: x.replace(b.split("->")[0], b.split("->")[1]))
        else:
            funcs.append(lambda x, b=b: x + b if x != "0" else b)

    visited = set()
    queue = deque(["0"])
    while True:
        size = len(queue)
        if size == 0:
            break
        for k in range(size):
            curr = queue.popleft()
            visited.add(int(curr))
            for f in funcs:
                next = f(curr)
                if len(next) <= 4 and int(next) not in visited:
                    queue.append(next)

    print(sum(visited))
