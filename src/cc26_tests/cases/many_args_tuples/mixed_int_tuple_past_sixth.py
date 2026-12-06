# Ints and tuples alternate past the sixth argument while the collector runs
# in the callee: a mixed pointer mask (tuple variant) or mixed roots (stack).
def take(
    a: int,
    b: int,
    c: int,
    d: int,
    e: int,
    f: int,
    g: int,
    h: tuple[int, int],
    i: int,
    j: tuple[int],
) -> int:
    k = 0
    while k < 10000:
        t = (k, g)
        k = k + 1 + t[1] - t[1]
    return g + h[0] + h[1] + i + j[0]


x = input_int()
print(take(1, 2, 3, 4, 5, 6, x, (x + 1, x + 2), x + 3, (x + 4,)))
