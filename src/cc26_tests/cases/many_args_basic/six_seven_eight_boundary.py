# 6 parameters fit in registers, the 7th and 8th do not.
def f6(a: int, b: int, c: int, d: int, e: int, f: int) -> int:
    return a + b + c + d + e + f


def f7(a: int, b: int, c: int, d: int, e: int, f: int, g: int) -> int:
    return a + b + c + d + e + f + 100 * g


def f8(a: int, b: int, c: int, d: int, e: int, f: int, g: int, h: int) -> int:
    return a + b + c + d + e + f + 100 * g + 10000 * h


x = input_int()
print(f6(x, 2, 3, 4, 5, 6))
print(f7(x, 2, 3, 4, 5, 6, 7))
print(f8(x, 2, 3, 4, 5, 6, 7, 8))
