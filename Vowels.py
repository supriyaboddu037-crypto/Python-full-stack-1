sequence = ['g', 'e', 'e', 'j', 'k', 's', 'p', 'r']

def fun(i):
    vowels = ['a', 'e', 'i', 'o', 'u']
    return i in vowels

result = filter(fun, sequence)
print(list(result))
