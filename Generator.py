def squares_gen(n):
    for i in range(1, n + 1):
        yield i * i

for num in squares_gen(5):
    print(num)
