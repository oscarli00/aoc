if __name__ == "__main__":
    with open("input.txt") as f:
        seed = f.readline().split(": ")[1].strip()
        start = int(f.readline().split(": ")[1].strip())
        length = int(f.readline().split(": ")[1].strip())

    curr = seed
    n = 1
    while len(curr) < start - 1 + length:
        sub = curr[n - 1 : n - 1 + n]
        curr += sub[::-1]
        n += 1

    print(curr[start - 1 : start - 1 + length])
