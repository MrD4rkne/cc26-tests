def pick(a: int, b: int, c: int, d: int, e: int, f: int, g: bool, h: bool) -> int:
    if g and not h:
        return a
    if h:
        return b
    return c


x = input_int()
print(pick(1, 2, 3, 4, 5, 6, x > 0, x > 5))
print(pick(1, 2, 3, 4, 5, 6, x < 0, x == 3))
print(pick(1, 2, 3, 4, 5, 6, False, False))
