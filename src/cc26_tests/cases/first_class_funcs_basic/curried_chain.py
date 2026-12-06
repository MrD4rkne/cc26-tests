from typing import Callable


def inc(x: int) -> int:
    return x + 1


def id_fn(f: Callable[[int], int]) -> Callable[[int], int]:
    return f


print(id_fn(id_fn(inc))(1))
