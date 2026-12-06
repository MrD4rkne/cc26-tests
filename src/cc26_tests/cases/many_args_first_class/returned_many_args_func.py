from typing import Callable


def s8(a: int, b: int, c: int, d: int, e: int, f: int, g: int, h: int) -> int:
    return 10 * a + h


def d8(a: int, b: int, c: int, d: int, e: int, f: int, g: int, h: int) -> int:
    return 10 * h + a


def pick(x: int) -> Callable[[int, int, int, int, int, int, int, int], int]:
    if x > 0:
        return s8
    return d8


x = input_int()
print(pick(x)(1, 2, 3, 4, 5, 6, 7, 8))
print(pick(-x)(1, 2, 3, 4, 5, 6, 7, 8))
