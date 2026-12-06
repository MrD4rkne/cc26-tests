from typing import Callable


def pair(x: int) -> tuple[int, int]:
    return x, x + 1


def get() -> Callable[[int], tuple[int, int]]:
    return pair


t = get()(5)
print(t[0] + t[1])
