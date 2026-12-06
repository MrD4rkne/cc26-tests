# Each call pushes 14 stack arguments (112 bytes); without cleanup 300000
# calls leak about 34 MB, past a 16 MiB stack limit.
def f(
    p0: int,
    p1: int,
    p2: int,
    p3: int,
    p4: int,
    p5: int,
    p6: int,
    p7: int,
    p8: int,
    p9: int,
    p10: int,
    p11: int,
    p12: int,
    p13: int,
    p14: int,
    p15: int,
    p16: int,
    p17: int,
    p18: int,
    p19: int,
) -> int:
    return p0 + p19


n = input_int()
i = 0
acc = 0
while i < n:
    acc = acc + f(i, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2 * i)
    i = i + 1
print(acc)
print(i)
