# Arguments go left to right: the tuple from mk(1) is pending while the
# later arguments allocate enough to make the collector run.
def mk(n: int) -> tuple[int, int]:
    return (n, 2 * n)


def churn_mk(n: int) -> tuple[int, int]:
    i = 0
    t = (0, 0)
    while i < 5000:
        t = (i, n)
        i = i + 1
    return (n, 2 * t[1])


def take(
    a: int,
    b: int,
    c: int,
    d: int,
    e: int,
    f: int,
    g: tuple[int, int],
    h: tuple[int, int],
    i: tuple[int, int],
) -> int:
    return g[0] + g[1] + 10 * h[0] + 100 * h[1] + 1000 * i[0] + 10000 * i[1]


print(take(1, 2, 3, 4, 5, 6, mk(input_int()), churn_mk(2), churn_mk(3)))
