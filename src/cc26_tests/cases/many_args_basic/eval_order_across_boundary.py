# Arguments are evaluated left to right even though the ones past the sixth
# are pushed last-first.
def noisy(x: int) -> int:
    print(x)
    return x


def f(a: int, b: int, c: int, d: int, e: int, g: int, h: int, i: int) -> int:
    return a + b + c + d + e + g + h + i


print(f(noisy(1), noisy(2), noisy(3), noisy(4), noisy(5), noisy(6), noisy(7), noisy(8)))
