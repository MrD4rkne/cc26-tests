def inc(x: int) -> int:
    return x + 1


def dbl(x: int) -> int:
    return x * 2


f = inc
g = dbl
a = input_int()
b = a + 1
c = b + 1
d = c + 1
e = d + 1
h = e + 1
i = h + 1
j = i + 1
k = j + 1
l = k + 1
m = l + 1
n = m + 1
o = n + 1
p = o + 1
q = p + 1
r = f(g(a))
print(r + a + b + c + d + e + h + i + j + k + l + m + n + o + p + q)
print(f(q) + g(p))
