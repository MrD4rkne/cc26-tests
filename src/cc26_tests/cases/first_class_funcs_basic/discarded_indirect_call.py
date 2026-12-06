from typing import Callable


def show(x: int) -> int:
    print(x)
    return x


def each(f: Callable[[int], int], n: int) -> int:
    i = 0
    while i < n:
        f(i)
        i = i + 1
    return 0


g = show
g(7)
each(g, 3)
