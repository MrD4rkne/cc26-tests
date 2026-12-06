# More values live across the call than there are registers.
def f(a: int, b: int, c: int, d: int, e: int, g: int, h: int, i: int) -> int:
    return a + 2 * b + 3 * c + 4 * d + 5 * e + 6 * g + 7 * h + 8 * i


x = input_int()
v1 = x + 1
v2 = x + 2
v3 = x + 3
v4 = x + 4
v5 = x + 5
v6 = x + 6
v7 = x + 7
v8 = x + 8
v9 = x + 9
v10 = x + 10
v11 = x + 11
v12 = x + 12
v13 = x + 13
v14 = x + 14
r = f(v1, v2, v3, v4, v5, v6, v7, v8)
print(r)
print(v1 + v2 + v3 + v4 + v5 + v6 + v7 + v8 + v9 + v10 + v11 + v12 + v13 + v14)
