from typing import Callable


def inc(x: int) -> int:
    return x + 1


def dbl(x: int) -> int:
    return x * 2


def apply_last(
    a: int,
    b: int,
    c: int,
    d: int,
    e: int,
    f: int,
    g: Callable[[int], int],
    h: Callable[[int], int],
) -> int:
    return g(a) + 100 * h(f)


print(apply_last(1, 2, 3, 4, 5, 6, inc, dbl))
print(apply_last(1, 2, 3, 4, 5, 6, dbl, inc))
