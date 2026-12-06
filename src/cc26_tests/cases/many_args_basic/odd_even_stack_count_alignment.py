# 1 to 4 stack arguments: odd counts need 8 bytes of padding to keep %rsp
# 16-byte aligned at the call, which print checks one and two levels down.
def deeper(x: int) -> int:
    print(x)
    return x


def f7(a: int, b: int, c: int, d: int, e: int, f: int, g: int) -> int:
    print(g)
    return deeper(g + a)


def f8(a: int, b: int, c: int, d: int, e: int, f: int, g: int, h: int) -> int:
    print(h)
    return deeper(h + a) + f7(a, b, c, d, e, f, g)


def f9(a: int, b: int, c: int, d: int, e: int, f: int, g: int, h: int, i: int) -> int:
    print(i)
    return deeper(i + a) + f8(a, b, c, d, e, f, g, h)


def f10(
    a: int, b: int, c: int, d: int, e: int, f: int, g: int, h: int, i: int, j: int
) -> int:
    print(j)
    return deeper(j + a) + f9(a, b, c, d, e, f, g, h, i)


print(f7(1, 2, 3, 4, 5, 6, 7))
print(f8(1, 2, 3, 4, 5, 6, 7, 8))
print(f9(1, 2, 3, 4, 5, 6, 7, 8, 9))
print(f10(1, 2, 3, 4, 5, 6, 7, 8, 9, 10))
