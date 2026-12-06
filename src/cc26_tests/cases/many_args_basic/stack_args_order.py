# Each argument is one digit, so any swap among the arguments past the sixth
# (pushed last-first) shows as swapped digits.
def digits(
    a: int, b: int, c: int, d: int, e: int, f: int, g: int, h: int, i: int
) -> int:
    return (
        100000000 * a
        + 10000000 * b
        + 1000000 * c
        + 100000 * d
        + 10000 * e
        + 1000 * f
        + 100 * g
        + 10 * h
        + i
    )


print(digits(1, 2, 3, 4, 5, 6, 7, 8, 9))
print(digits(9, 8, 7, 6, 5, 4, 3, 2, input_int()))
