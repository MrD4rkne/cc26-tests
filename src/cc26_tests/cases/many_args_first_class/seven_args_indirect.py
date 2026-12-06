from typing import Callable


def s(a: int, b: int, c: int, d: int, e: int, f: int, g: int) -> int:
    return a + b + c + d + e + f + 100 * g


def call7(h: Callable[[int, int, int, int, int, int, int], int]) -> int:
    return h(1, 2, 3, 4, 5, 6, 7)


print(call7(s))
