if __name__ == "__main__":

    acc = 2026
    with open("input.txt") as f:
        for l in f.readlines():
            rhs = l.split("= ")[1].strip()
            if rhs.startswith("acc"):
                if "if" in rhs:
                    cond = rhs.split("if ")[1]
                    if (">" in cond and acc > int(cond.split("> ")[1])) or (
                        "<" in cond and acc < int(cond.split("< ")[1])
                    ):
                        acc += int(rhs.split(" if")[0].split("+ ")[1])
                else:
                    acc += int(rhs.split("+ ")[1])
            else:
                if "if" in rhs:
                    cond = rhs.split("if ")[1]
                    if (">" in cond and acc > int(cond.split("> ")[1])) or (
                        "<" in cond and acc < int(cond.split("< ")[1])
                    ):
                        acc = int(rhs.split(" if")[0].split(" - acc")[0]) - acc
                else:
                    acc = int(rhs.split(" - acc")[0]) - acc

    print(acc)
