ages = [10, 20, 30, 4, 5, 9]

def sample(x):
    if x > 18:
        return True
    else:
        return False

result = filter(sample, ages)
print(list(result))   # [20, 30]
