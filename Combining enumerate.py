def even_numbers():
    for i in range(2, 11, 2):
        yield i

for index, num in enumerate(even_numbers(), start=1):
    print(f"Even #{index}: {num}")
