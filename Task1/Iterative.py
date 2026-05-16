import timeit

def sum_iterative(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

def fibonacci_iterative(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1

    a = 0
    b = 1

    for i in range(2, n + 1):
        c = a + b
        a = b
        b = c

    return b

def factorial_iterative(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


sizes = [5, 10, 20]

for n in sizes:
    print(f"\nInput size: {n}")

    sum_time = timeit.timeit(lambda: sum_iterative(n), number=1000)
    print(f"Iterative sum({n}) = {sum_iterative(n)}, Time: {sum_time:.6f}")

    fib_time = timeit.timeit(lambda: fibonacci_iterative(n), number=10)
    print(f"Iterative fibonacci({n}) = {fibonacci_iterative(n)}, Time: {fib_time:.6f}")

    fact_time = timeit.timeit(lambda: factorial_iterative(n), number=1000)
    print(f"Iterative factorial({n}) = {factorial_iterative(n)}, Time: {fact_time:.6f}")