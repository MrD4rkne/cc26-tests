from typing import Callable


def read() -> int:
    return input_int()


def call0(f: Callable[[], int]) -> int:
    return f() + f()


print(call0(read))
