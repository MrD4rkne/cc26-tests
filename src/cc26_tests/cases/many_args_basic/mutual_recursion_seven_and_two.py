def big(n: int, a: int, b: int, c: int, d: int, e: int, f: int) -> int:
    if n <= 0:
        return a + b + c + d + e + f
    return small(n - 1, a + f)


def small(n: int, x: int) -> int:
    if n <= 0:
        return x
    return big(n - 1, x, 1, 2, 3, 4, n)


print(big(input_int(), 1, 2, 3, 4, 5, 6))
