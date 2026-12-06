# pushq takes only a sign-extended 32-bit immediate.
def f(a: int, b: int, c: int, d: int, e: int, g: int, h: int, i: int) -> int:
    print(h)
    print(i)
    return h + i


print(f(1, 2, 3, 4, 5, 6, 1099511627776, -5))
print(f(1, 2, 3, 4, 5, 6, -1099511627776, 4294967295))
