from typing import Callable


def twice(f: Callable[[int], int], x: int) -> int:
    return f(f(x))


def inc(x: int) -> int:
    return x + 1


print(twice(inc, 40))
