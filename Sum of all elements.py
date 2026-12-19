from functools import reduce

seq = [10, 20, 30, 40]

def function(a, b):
    return a + b

result = reduce(function, seq)
print(result)
