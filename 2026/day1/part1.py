from collections import defaultdict

if __name__ == "__main__":
    counts = defaultdict(int)

    with open("input.txt") as f:
        for x in f.readlines():
            counts[int(x)] += 1

    sorted = sorted(counts.items(), key=lambda item: item[1], reverse=True)

    print(sorted[0][0]*sorted[1][0]*sorted[2][0])