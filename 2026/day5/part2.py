from collections import deque

if __name__ == "__main__":
    visited = set()
    queue = deque(["0"])
    while True:
        size = len(queue)
        if size == 0:
            break
        for k in range(size):
            curr = queue.popleft()
            if len(curr) > 4 or int(curr) in visited:
                continue
            visited.add(int(curr))
            
            queue.append(curr + "6" if curr != "0" else "6")
            queue.append(f"{int(curr):o}")
            queue.append(str(int(curr) * 5))
            queue.append(curr.replace("0", "3"))
            queue.append(curr.replace("1", "9"))
            queue.append(str(int(curr) * 9))
            queue.append(curr[:-1] if len(curr) > 1 else "0")
            queue.append(str(int(curr) // 2))
            queue.append(curr + "9" if curr != "0" else "9")

    print(sum(visited))
