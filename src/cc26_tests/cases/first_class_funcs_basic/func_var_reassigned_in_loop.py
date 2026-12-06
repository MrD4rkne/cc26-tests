def inc(x: int) -> int:
    return x + 1


def dbl(x: int) -> int:
    return x * 2


f = inc
i = 0
acc = 1
while i < 4:
    acc = f(acc)
    f = dbl if i == 1 else f
    i = i + 1
print(acc)
