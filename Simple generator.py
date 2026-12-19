def simpleGeneratorFun(): 
    yield 1
    yield 2
    yield 3

x = simpleGeneratorFun()

print(next(x))  # 1
print(next(x))  # 2
print(next(x))  # 3
