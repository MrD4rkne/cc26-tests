from typing import Callable


def fact(f: Callable[[int], int], n: int) -> int:
    if n == 0:
        return 1
    return n * f(n - 1)


def go(n: int) -> int:
    return fact(go, n)


print(go(10))
