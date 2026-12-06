from typing import Callable


def inc(x: int) -> int:
    return x + 1


def id_fn(f: Callable[[int], int]) -> Callable[[int], int]:
    return f


def apply_wrapper(
    w: Callable[[Callable[[int], int]], Callable[[int], int]],
    f: Callable[[int], int],
    x: int,
) -> int:
    return w(f)(x)


print(apply_wrapper(id_fn, inc, 41))
