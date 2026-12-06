# Tuples passed past the sixth argument must stay roots while the callee
# makes the collector run.
def churn(n: int) -> int:
    i = 0
    s = 0
    while i < n:
        t = (i, i + 1)
        s = s + t[1] - t[0]
        i = i + 1
    return s


def take(
    a: int,
    b: int,
    c: int,
    d: int,
    e: int,
    f: int,
    g: tuple[int, int],
    h: tuple[int, int],
) -> int:
    s = churn(20000)
    return g[0] + 10 * g[1] + 100 * h[0] + 1000 * h[1] + s


x = input_int()
print(take(1, 2, 3, 4, 5, 6, (x, x + 1), (x + 2, x + 3)))
