from typing import Callable


def inc(x: int) -> int:
    return x + 1


def run(p: tuple[Callable[[int], int], int]) -> int:
    return p[0](p[1])


print(run((inc, 41)))
