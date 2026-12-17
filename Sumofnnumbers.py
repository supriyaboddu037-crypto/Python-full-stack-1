def sum_of_n_numbers(n):
    if n <= 1:
        return n
    else:
        return n + sum_of_n_numbers(n - 1)

print(sum_of_n_numbers(5))
