def inc(x: int) -> int:
    return x + 1


def dbl(x: int) -> int:
    return x * 2


fs = (inc, dbl, (inc, 0))
i = 0
acc = 0
junk = (0, (0, 0), fs)
while i < 20000:
    junk = (i, (i, i), fs)
    acc = fs[0](acc) if i < 10000 else fs[2][0](acc)
    i = i + 1
print(acc)
print(fs[1](junk[0]))
