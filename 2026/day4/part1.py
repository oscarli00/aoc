if __name__ == "__main__":
    ans = 0
    with open("input.txt") as f:
        for line in f.readlines():
            l = line.strip()
            for k in range(1, len(l) + 1):
                success = True
                for i in range(k):
                    unique = set()
                    for curr in range(i, len(l), k):
                        c = l[curr]
                        if c != "?":
                            unique.add(c)
                            if len(unique) > 1:
                                success = False
                                break
                if success:
                    ans += k
                    break

    print(ans)
