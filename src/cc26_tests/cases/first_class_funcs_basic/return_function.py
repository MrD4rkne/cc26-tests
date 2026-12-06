from typing import Callable


def inc(x: int) -> int:
    return x + 1


def dec(x: int) -> int:
    return x - 1


def pick(n: int) -> Callable[[int], int]:
    if n > 0:
        return inc
    return dec


print(pick(1)(10))
print(pick(0)(10))
