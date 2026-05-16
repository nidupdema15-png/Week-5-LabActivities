import timeit

def sum_recursive(n):
    if n == 1:
        return 1
    return n + sum_recursive(n - 1)

def fibonacci_recursive(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

def factorial_recursive(n):
    if n == 0:
        return 1
    return n * factorial_recursive(n - 1)


sizes = [5, 10, 20]

for n in sizes:
    print(f"\nInput size: {n}")

    sum_time = timeit.timeit(lambda: sum_recursive(n), number=1000)
    print(f"Recursive sum({n}) = {sum_recursive(n)}, Time: {sum_time:.6f}")

    fib_time = timeit.timeit(lambda: fibonacci_recursive(n), number=10)
    print(f"Recursive fibonacci({n}) = {fibonacci_recursive(n)}, Time: {fib_time:.6f}")

    fact_time = timeit.timeit(lambda: factorial_recursive(n), number=1000)
    print(f"Recursive factorial({n}) = {factorial_recursive(n)}, Time: {fact_time:.6f}")