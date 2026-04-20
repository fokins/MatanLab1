import math


def fn_value_power(x, n):
    m = 2 ** n
    return math.floor(m * math.cos(x)) / m


def fn_value_linear(x, n):
    m = n
    return math.floor(m * math.cos(x)) / m


def f_plus_value(fn_value, x, n):
    return max(fn_value(x, n), 0.0)


def f_minus_value(fn_value, x, n):
    return max(-fn_value(x, n), 0.0)


def support_points():
    return [k / 2 for k in range(9)]


def integral_f_plus(fn_value, n):
    total = 0.0
    for x in support_points():
        total += f_plus_value(fn_value, x, n)
    return total


def integral_f_minus(fn_value, n):
    total = 0.0
    for x in support_points():
        total += f_minus_value(fn_value, x, n)
    return total


def integral_fn(fn_value, n):
    return integral_f_plus(fn_value, n) - integral_f_minus(fn_value, n)


def exact_integral():
    return sum(math.cos(k / 2) for k in range(9))


def print_results(title, fn_value, n_values):
    exact = exact_integral()

    print(title)
    print()

    for n in n_values:
        I_plus = integral_f_plus(fn_value, n)
        I_minus = integral_f_minus(fn_value, n)
        I = I_plus - I_minus
        error = abs(I - exact)

        print(f"n = {n}")
        print(f"∫ f_n^+ dμ_F = {I_plus:.12f}")
        print(f"∫ f_n^- dμ_F = {I_minus:.12f}")
        print(f"∫ f_n dμ_F   = {I:.12f}")
        print(f"точное       = {exact:.12f}")
        print(f"ошибка       = {error:.12e}\n")


power_n_values = [1, 10, 20]
linear_n_values = [1, 100, 1000]

print_results("f_n(x) = floor(2^n cos x) / 2^n", fn_value_power, power_n_values)
print_results("f_n(x) = floor(n cos x) / n", fn_value_linear, linear_n_values)