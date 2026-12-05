from collections import defaultdict

if __name__ == "__main__":
    with open("input.txt") as f:
        input = f.readline()

    pattern = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}    

    counts = defaultdict(int)
    for c in input:
        counts[c] += 1

    ans = 0
    i = 0
    for c in "rvbgyo":
        if counts[c] > 0:
            dist = (pattern[c] - i) % 6 if i != pattern[c] else 6
            ans += dist + 6 * (counts[c] - 1)
            i = pattern[c]

    print(ans)
