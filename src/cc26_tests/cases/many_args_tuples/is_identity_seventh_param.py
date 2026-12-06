# A tuple passed past the sixth argument is the same object, not a copy.
# x is not a constant, so CPython does not fold the equal literals either.
def same(
    a: int,
    b: int,
    c: int,
    d: int,
    e: int,
    f: int,
    g: tuple[int, int],
    h: tuple[int, int],
) -> bool:
    return g is h


x = input_int()
p = (x, 2)
q = (x, 2)
print(1 if same(0, 0, 0, 0, 0, 0, p, p) else 0)
print(1 if same(0, 0, 0, 0, 0, 0, p, q) else 0)
