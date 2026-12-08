from collections import defaultdict

import z3

if __name__ == "__main__":
    idToLines = defaultdict(set)
    lineToIds = defaultdict(set)
    with open("input.txt") as f:
        for line in f.readlines():
            l = line.strip()
            ids = [l.split(" is ")[0]]
            if "from " in l:
                ids.append(l.split("from ")[1])
            elif "between " in l:
                ids.extend([x for x in l.split("between ")[1].split(" and ")])
                
            for id in ids:
                idToLines[id].add(l)
                lineToIds[l].add(id)

    relevantLines = set()
    visitedIds = set()

    def dfs(id):
        visitedIds.add(id)
        for line in idToLines[id]:
            relevantLines.add(line)
            for next in lineToIds[line]:
                if next not in visitedIds:
                    dfs(next)

    TARGET = "X"
    dfs(TARGET)

    s = z3.Solver()  # booooo
    for l in relevantLines:
        id = l.split(" is ")[0]
        id_x, id_y = z3.Real(id + "_x"), z3.Real(id + "_y")
        if "is at" in l:
            coord = l.split(" is at ")[1]
            x, y = [int(x) for x in coord.split(",")]
            s.add(id_x == x)
            s.add(id_y == y)
        elif "from" in l:
            diff, f = l.split(" is ")[1].split(" from ")
            f_x, f_y = z3.Real(f + "_x"), z3.Real(f + "_y")
            dx, dy = [int(n) for n in diff.split(",")]
            s.add(id_x == f_x + dx)
            s.add(id_y == f_y + dy)
        elif "between" in l:
            a, b = l.split(" between ")[1].split(" and ")
            a_x, a_y = z3.Real(a + "_x"), z3.Real(a + "_y")
            b_x, b_y = z3.Real(b + "_x"), z3.Real(b + "_y")
            s.add(id_x * 2 == a_x + b_x)
            s.add(id_y * 2 == a_y + b_y)
        else:
            raise Exception()

    if s.check():
        print(
            f"{s.model().eval(z3.Real(TARGET+"_x"))},{s.model().eval(z3.Real(TARGET+"_y"))}"
        )
