from typing import Callable


def s(a: int, b: int, c: int, d: int, e: int, f: int) -> int:
    return a + b + c + d + e + f


def call6(g: Callable[[int, int, int, int, int, int], int]) -> int:
    return g(1, 2, 3, 4, 5, 6)


print(call6(s))
