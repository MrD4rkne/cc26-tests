# The caller pops the stack arguments; popping too few or too many breaks
# the values middle and main keep across their calls.
def f(a: int, b: int, c: int, d: int, e: int, g: int, h: int, i: int) -> int:
    return a - i


def middle(x: int, y: int) -> int:
    p = x * 3
    q = y * 5
    r = f(x, y, p, q, x, y, p, q)
    return p + q + r


x = input_int()
y = input_int()
s = x + y
t = x * y
m = middle(x, y)
print(s)
print(t)
print(m)
print(middle(y, x) + s + t)
