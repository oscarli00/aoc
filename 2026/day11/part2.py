from time import sleep

if __name__ == "__main__":

    lines = []
    with open("input.txt") as f:
        for l in f.readlines():
            lines.append(l.strip())
    lines.reverse()

    def mergeIntervals(ranges):
        merged = []
        ranges.sort()
        start = ranges[0][0]
        stop = ranges[0][1]
        for r in ranges[1:]:
            if stop >= r[0] - 1:
                stop = max(stop, r[1])
            else:
                merged.append((start, stop))
                start, stop = r[0], r[1]
        merged.append((start, stop))
        return merged

    curr = [(2026, 2026)]
    for l in lines:
        next = []
        rhs = l.split("= ")[1]
        if rhs.startswith("acc"):
            if "if" in rhs:
                add = int(rhs.split(" if")[0].split("+ ")[1])
                # candidate = c - add
                cond = rhs.split("if ")[1]
                comp = (
                    int(cond.split("> ")[1])
                    if ">" in cond
                    else int(cond.split("< ")[1])
                )
                # if (">" in cond and c > comp+add) or (
                #     "<" in cond and c < comp+add)
                # ):
                #     # apply this to the whole range of numbers which satisfy c
                #     next.add(c-add)
                # if (">" in cond and c <= comp) or (
                #     "<" in cond and c >= comp
                # ):
                #     # apply this to the whole range of numbers which satisfy c
                #     next.add(c)

                if ">" in cond:
                    for r in curr:
                        if r[1] > comp + add:
                            next.append((max(r[0], comp + add + 1) - add, r[1] - add))
                        if r[0] <= comp:
                            next.append((r[0], min(r[1], comp)))
                elif "<" in cond:
                    for r in curr:
                        if r[0] < comp + add:
                            next.append((r[0] - add, min(r[1], comp + add - 1) - add))
                        if r[1] >= comp:
                            next.append((max(r[0], comp), r[1]))
            else:
                # apply this to the whole range
                add = int(rhs.split("+ ")[1])
                for r in curr:
                    next.append((r[0] - add, r[1] - add))
        else:
            if "if" in rhs:
                sub = int(rhs.split(" if")[0].split(" - acc")[0])
                # candidate = sub - c
                cond = rhs.split("if ")[1]
                comp = (
                    int(cond.split("> ")[1])
                    if ">" in cond
                    else int(cond.split("< ")[1])
                )
                # if (">" in cond and sub - comp > c) or ("<" in cond and sub - comp < c):
                #     # apply this to the whole range of numbers which satisfy c
                #     next.add(sub - c)
                # if (">" in cond and c <= comp) or ("<" in cond and c >= comp):
                #     # apply this to the whole range of numbers which satisfy c
                #     next.add(c)

                if ">" in cond:
                    for r in curr:
                        if r[0] < sub - comp:
                            next.append((sub - min(r[1], sub - comp - 1), sub - r[0]))
                        if r[0] <= comp:
                            next.append((r[0], min(r[1], comp)))
                elif "<" in cond:
                    for r in curr:
                        if r[1] > sub - comp:
                            next.append((sub - (r[1]), sub - max(r[0], sub - comp + 1)))
                        if r[1] >= comp:
                            next.append((max(r[0], comp), r[1]))

            else:
                # apply this to the whole range
                sub = int(rhs.split(" - acc")[0])
                for r in curr:
                    next.append((sub - r[1], sub - r[0]))
        curr = mergeIntervals(next)

    # print(curr)
    ans = 0
    for r in curr:
        ans += r[1] - r[0] + 1
    print(ans)
