def squares():
    n = 1
    while n <= 10:
        yield n * n
        n += 1

for i in squares():
    print(i)
