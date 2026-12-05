from collections import deque

if __name__ == "__main__":
    visited = set()
    queue = deque(["0"])
    for i in range(3):
        size = len(queue)
        for k in range(size):
            curr = queue.popleft()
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

    visited.update(int(n) for n in queue)

    print(sum(visited))
