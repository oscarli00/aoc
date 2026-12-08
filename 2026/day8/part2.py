from functools import cache
import math

if __name__ == "__main__":
    with open("input.txt") as f:
        seed = f.readline().split(": ")[1].strip()
        start = 100000000000000 + int(f.readline().split(": ")[1].strip())
        length = int(f.readline().split(": ")[1].strip())

    # password length after step n = len(seed) + n(n+1)/2

    # we need to extend the password until len(curr) >= start - 1 + length

    # how many steps is that?
    # len(curr) after step n = len(seed) + n(n+1)/2 >= start - 1 + length
    # n(n+1) >= 2(start - 1 + length - len(seed))
    # n^^2 + n - 2(start - 1 + length - len(seed)) >= 0
    # n >= (-1 +- sqrt(1+8(start - 1 + length - len(seed)))) / 2
    # take the ceiling value

    # password = curr[start - 1 : start - 1 + length] at n
    #
    # let prev be the previous string at n-1
    # len(prev) = len(curr) - n
    # curr = prev + reversed(prev[n - 1 : n - 1 + n])
    # password = curr[start - 1 : start - 1 + length]
    # hence password = (prev + reversed(prev[n - 1 : n - 1 + n]))[start - 1 : start - 1 + length]

    # what if length is always 1
    # curr[i] = (prev + reversed(prev[n - 1 : n - 1 + n]))[start - 1]
    # where n = (-1 + sqrt(1+8(start - len(seed)))) / 2
    # let index i after step n = len(curr)-1-j where j<n
    # curr[i] = prev[n-1+j]

    @cache
    def calculate(i):
        if i < len(seed):
            return seed[i]

        n = math.ceil(0.5 * (-1 + math.sqrt(1 + 8 * (i + 1 - len(seed)))))
        currLen = int(len(seed) + n * (n + 1) / 2)
        assert i >= currLen - n

        j = currLen - 1 - i
        return calculate(n - 1 + j)

    print("".join([calculate(i) for i in range(start - 1, start - 1 + length)]))
