# A call with stack arguments inside the stack arguments of another call.
def f(a: int, b: int, c: int, d: int, e: int, g: int, h: int) -> int:
    return 10 * a + h - b


print(f(1, 2, 3, 4, 5, 6, f(7, 8, 9, 1, 2, 3, f(4, 5, 6, 7, 8, 9, 1))))
print(f(f(1, 2, 3, 4, 5, 6, 7), 2, 3, 4, 5, 6, f(9, 8, 7, 6, 5, 4, 3)))
