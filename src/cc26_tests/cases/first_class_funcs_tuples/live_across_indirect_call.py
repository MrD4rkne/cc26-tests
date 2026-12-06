from typing import Callable


def inc(x: int) -> int:
    return x + 1


def apply(f: Callable[[int], int], a: int, b: int) -> int:
    t = (a, b)
    r = f(a)
    return r + t[1] + b


print(apply(inc, input_int(), 5))
