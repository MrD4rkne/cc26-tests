def inc(x: int) -> int:
    return x + 1


def dbl(x: int) -> int:
    return x * 2


fs = (inc, dbl)
print(fs[0](5))
print(fs[1](5))
