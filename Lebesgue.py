import math

PI = math.pi
COS_4 = math.cos(4.0)


def fn_value(x, n):
    m = 2 ** n
    return math.floor(m * math.cos(x)) / m


def f_plus_value(x, n):
    return max(fn_value(x, n), 0.0)


def f_minus_value(x, n):
    return max(-fn_value(x, n), 0.0)


def length_on_0_pi(a, b):
    left_value = max(a, -1.0)
    right_value = min(b, 1.0)
    if left_value >= right_value:
        return 0.0
    return math.acos(left_value) - math.acos(right_value)


def length_on_pi_4(a, b):
    left_value = max(a, -1.0)
    right_value = min(b, COS_4)
    if left_value >= right_value:
        return 0.0
    return math.acos(left_value) - math.acos(right_value)


def level_set_measure(k, n):
    m = 2 ** n
    a = k / m
    b = (k + 1) / m
    return length_on_0_pi(a, b) + length_on_pi_4(a, b)


def integral_f_plus(n):
    m = 2 ** n
    total = 0.0
    for k in range(0, m):
        total += (k / m) * level_set_measure(k, n)
    return total


def integral_f_minus(n):
    m = 2 ** n
    total = 0.0
    for k in range(-m, 0):
        total += (-k / m) * level_set_measure(k, n)
    return total


def integral_fn(n):
    return integral_f_plus(n) - integral_f_minus(n)


def exact_integral():
    return math.sin(4.0)


n_values = [1, 10, 30]
exact = exact_integral()

for n in n_values:
    I_plus = integral_f_plus(n)
    I_minus = integral_f_minus(n)
    I = I_plus - I_minus
    error = abs(I - exact)

    print(f"n = {n}")
    print(f"∫ f_n^+ dμ = {I_plus:.12f}")
    print(f"∫ f_n^- dμ = {I_minus:.12f}")
    print(f"∫ f_n dμ   = {I:.12f}")
    print(f"точное     = {exact:.12f}")
    print(f"ошибка     = {error:.12e}")
    print("-" * 40)