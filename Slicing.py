lst = [1, 2, 3, 4, 5, 6, 7]

# Indexing (0-based)
print(lst[0])   # 1
print(lst[3])   # 4
print(lst[-1])  # last element -> 7

# Slicing
print(lst[0:6])   # elements 0..5
print(lst[:])      # full copy
print(lst[2:5])    # elements 2..4
print(lst[1:6:2])  # step slicing: indices 1,3,5
print(lst[-3:])    # last 3 elements
print(lst[:-1])    # all except last
print(lst[-3:-1])  # slice from -3 up to -2
