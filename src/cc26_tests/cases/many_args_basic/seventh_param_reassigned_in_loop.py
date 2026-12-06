def count(a: int, b: int, c: int, d: int, e: int, f: int, g: int) -> int:
    s = 0
    while g > 0:
        s = s + g + a
        g = g - 1
    return s + g


print(count(1, 0, 0, 0, 0, 0, input_int()))
