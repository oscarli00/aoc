if __name__ == "__main__":
    with open("input.txt") as f:
        input = f.readline()

    pattern = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}    

    ans = 0
    i = 0
    for c in input:
        ans += (pattern[c] - i) % 6 if i != pattern[c] else 6
        i = pattern[c]

    print(ans)
