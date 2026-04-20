import math


def fn_value(x, n):
    m = 2 ** n
    return math.floor(m * math.cos(x)) / m


def f_plus_value(x, n):
    return max(fn_value(x, n), 0.0)


def f_minus_value(x, n):
    return max(-fn_value(x, n), 0.0)


def support_points():
    return [k / 2 for k in range(9)]


def integral_f_plus(n):
    total = 0.0
    for x in support_points():
        total += f_plus_value(x, n)
    return total


def integral_f_minus(n):
    total = 0.0
    for x in support_points():
        total += f_minus_value(x, n)
    return total


def integral_fn(n):
    return integral_f_plus(n) - integral_f_minus(n)


def exact_integral():
    return sum(math.cos(k / 2) for k in range(9))


n_values = [1, 10, 100]
exact = exact_integral()

for n in n_values:
    I_plus = integral_f_plus(n)
    I_minus = integral_f_minus(n)
    I = I_plus - I_minus
    error = abs(I - exact)

    print(f"n = {n}")
    print(f"∫ f_n^+ dμ_F = {I_plus:.12f}")
    print(f"∫ f_n^- dμ_F = {I_minus:.12f}")
    print(f"∫ f_n dμ_F   = {I:.12f}")
    print(f"точное       = {exact:.12f}")
    print(f"ошибка       = {error:.12e}")
    print("-" * 40)