def s7(a: int, b: int, c: int, d: int, e: int, f: int, g: int) -> int:
    return a + g


def d7(a: int, b: int, c: int, d: int, e: int, f: int, g: int) -> int:
    return a - g


h = s7
flip = True
i = 0
acc = 0
while i < 4:
    acc = 10 * acc + h(i, 0, 0, 0, 0, 0, 7)
    h = d7 if flip else s7
    flip = not flip
    i = i + 1
print(acc)
