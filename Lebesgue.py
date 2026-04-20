import math


def fn_power(x, n):
    m = 2 ** n
    return math.floor(m * math.cos(x)) / m


def fn_linear(x, n):
    m = n
    return math.floor(m * math.cos(x)) / m


def m_power(n):
    return 2 ** n


def m_linear(n):
    return n


def f_plus_value(fn, x, n):
    return max(fn(x, n), 0.0)


def f_minus_value(fn, x, n):
    return max(-fn(x, n), 0.0)


def length_on_0_pi(a, b):
    left_value = max(a, -1.0)
    right_value = min(b, 1.0)
    if left_value >= right_value:
        return 0.0
    return math.acos(left_value) - math.acos(right_value)


def length_on_pi_4(a, b):
    left_value = max(a, -1.0)
    right_value = min(b, math.cos(4.0))
    if left_value >= right_value:
        return 0.0
    return math.acos(left_value) - math.acos(right_value)


def level_set_measure(m_fn, k, n):
    m = m_fn(n)
    a = k / m
    b = (k + 1) / m
    return length_on_0_pi(a, b) + length_on_pi_4(a, b)


def integral_f_plus(m_fn, n):
    m = m_fn(n)
    total = 0.0
    for k in range(0, m):
        total += (k / m) * level_set_measure(m_fn, k, n)
    return total


def integral_f_minus(m_fn, n):
    m = m_fn(n)
    total = 0.0
    for k in range(-m, 0):
        total += (-k / m) * level_set_measure(m_fn, k, n)
    return total


def integral_fn(m_fn, n):
    return integral_f_plus(m_fn, n) - integral_f_minus(m_fn, n)


def exact_integral():
    return math.sin(4.0)


def print_results(title, m_fn, n_values):
    exact = exact_integral()

    print(title)
    print()

    for n in n_values:
        I_plus = integral_f_plus(m_fn, n)
        I_minus = integral_f_minus(m_fn, n)
        I = I_plus - I_minus
        error = abs(I - exact)

        print(f"n = {n}")
        print(f"∫ f_n^+ dμ = {I_plus:.12f}")
        print(f"∫ f_n^- dμ = {I_minus:.12f}")
        print(f"∫ f_n dμ   = {I:.12f}")
        print(f"точное     = {exact:.12f}")
        print(f"ошибка     = {error:.12e}")
        print()


power_n_values = [1, 10, 20]
linear_n_values = [10, 100, 1000]

print_results("f_n(x) = floor(2^n cos x) / 2^n", m_power, power_n_values)
print_results("f_n(x) = floor(n cos x) / n", m_linear, linear_n_values)