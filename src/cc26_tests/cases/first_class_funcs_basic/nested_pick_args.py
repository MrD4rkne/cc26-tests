from typing import Callable


def inc(x: int) -> int:
    return x + 1


def dec(x: int) -> int:
    return x - 1


def pick(n: int) -> Callable[[int], int]:
    return inc if n > 0 else dec


print(pick(1)(pick(0)(pick(1)(10))) + pick(0)(1))
