# Each level rotates its stack and register parameters into the next call
# and keeps n across it.
def rot(n: int, a: int, b: int, c: int, d: int, e: int, f: int, g: int) -> int:
    if n == 0:
        return 1000000 * a + 100000 * b + 10000 * c + 1000 * d + 100 * e + 10 * f + g
    r = rot(n - 1, b, c, d, e, f, g, a)
    return r + n


print(rot(input_int(), 1, 2, 3, 4, 5, 6, 7))
