def f(
    p0: int,
    p1: int,
    p2: int,
    p3: int,
    p4: int,
    p5: int,
    p6: int,
    p7: int,
    p8: int,
    p9: int,
    p10: int,
    p11: int,
    p12: int,
    p13: int,
    p14: int,
    p15: int,
    p16: int,
    p17: int,
    p18: int,
    p19: int,
) -> int:
    print(p6)
    print(p13)
    print(p19)
    return p0 + p6 * 100 + p19 * 10000


x = input_int()
print(f(x, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, x + 19))
