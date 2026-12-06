def inc(x: int) -> int:
    return x + 1


def dbl(x: int) -> int:
    return x * 2


f = inc if input_int() > 0 else dbl
print(f(10))
