import time

if __name__ == "__main__":
    start = time.perf_counter()

    code = ""
    with open("input.txt") as f:
        for line in f.readlines():
            code += line.strip()

    ans = 0
    for k in range(1, len(code) + 1):
        success = True
        for i in range(k):
            unique = set()
            for curr in range(i, len(code), k):
                c = code[curr]
                if c != "?":
                    unique.add(c)
                    if len(unique) > 1:
                        success = False
                        break
        if success:
            ans += k
            break

    print(ans)

    print(f"Elapsed time: {time.perf_counter()-start:.3f} seconds")
