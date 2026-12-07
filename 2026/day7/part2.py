from collections import defaultdict
import matplotlib.pyplot as plt

if __name__ == "__main__":
    subjectCounts = defaultdict(set)
    idToIns = defaultdict(list)

    unsolved = set()

    with open("input.txt") as f:
        for line in f.readlines():
            l = line.strip()
            ids = [l.split(" is ")[0]]
            if "from" in l:
                ids.append(l.split("from ")[1])
            elif "between" in l:
                ids.extend([x for x in l.split("between ")[1].split(" and ")])

            subjectCounts[l].update(ids)
            for id in ids:
                idToIns[id].append(l)
                unsolved.add(id)

    solvable = []
    for k, v in subjectCounts.items():
        if len(v) == 1:
            solvable.append(k)

    visited = {}
    TARGET = "TBC"
    while TARGET not in visited:
        if len(solvable) == 0:
            unsolved -= visited.keys()
            
            #for v in visited.keys():
            for l, ids in subjectCounts.items():
                print(l,ids) if len(ids)>0 else None
                # if len(ids) > 1:
                #     for id in ids:
                #         if id in visited:
                #             print("wtf")
        #   x,y = zip(*visited.values())
        #   plt.scatter(x,y)
        #   plt.show()

        l = solvable.pop()
        id, ins = l.strip().split(" is ")
        if ins.startswith("at"):
            x, y = [int(n) for n in ins[3:].split(",")]
            visited[id] = (x, y)
            known = id
        elif ins.startswith("-") or ins.startswith("+"):
            diff, c = ins.split(" from ")
            if id not in visited:
                cPos = visited[c]
                dx, dy = [int(n) for n in diff.split(",")]
                visited[id] = (cPos[0] + dx, cPos[1] + dy)
                known = id
            else:
                assert c not in visited
                idPos = visited[id]
                dx, dy = [int(n) for n in diff.split(",")]
                visited[c] = (idPos[0] - dx, idPos[1] - dy)
                known = c
        elif ins.startswith("between"):
            a, b = ins[8:].split(" and ")
            if id not in visited:
                visited[id] = (
                    (visited[a][0] + visited[b][0]) // 2,
                    (visited[a][1] + visited[b][1]) // 2,
                )
                known = id
            elif a not in visited:
                visited[a] = (
                    visited[id][0] * 2 - visited[b][0],
                    visited[id][1] * 2 - visited[b][1],
                )
                known = a
            elif b not in visited:
                visited[b] = (
                    visited[id][0] * 2 - visited[a][0],
                    visited[id][1] * 2 - visited[a][1],
                )
                known = b
            else:
                raise Exception()
        else:
            raise Exception()
        for l in idToIns[known]:
            subjectCounts[l].remove(known)
            if len(subjectCounts[l]) == 1:
                solvable.append(l)

    pos = visited[TARGET]
    print(f"{pos[0]},{pos[1]}")
