from typing import Callable


def positive(x: int) -> bool:
    return x > 0


def count_down(p: Callable[[int], bool], n: int) -> int:
    steps = 0
    while p(n):
        n = n - 1
        steps = steps + 1
    if p(steps):
        return steps
    return 0 - 1


print(count_down(positive, input_int()))
