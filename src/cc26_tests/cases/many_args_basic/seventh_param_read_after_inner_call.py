def inner(x: int) -> int:
    return x * 2


def outer(a: int, b: int, c: int, d: int, e: int, f: int, g: int, h: int) -> int:
    r = inner(a)
    return r + 10 * g + 100 * h


print(outer(input_int(), 0, 0, 0, 0, 0, 3, 4))
