lst = [1, 2, 3]

# append - adds one element at the end
lst.append(4)  # [1,2,3,4]

# extend - merges another iterable
lst.extend([5, 6])  # [1,2,3,4,5,6]

# pop - remove and return by index (default last)
last = lst.pop()    # last element
third = lst.pop(2)  # element at index 2

# remove - remove by value (first occurrence)
lst.remove(2)

# index - returns index of first occurrence
idx = lst.index(3)

# count - number of occurrences
cnt = lst.count(10)

# clear - empties the list
lst.clear()

# copy - shallow copy of the list
l_copy = lst.copy()

# sort - in-place sort
lst = [8, 2, 3, 5, 8, 9]
lst.sort()               # ascending
lst.sort(reverse=True)   # descending

# reverse - in-place reverse
lst.reverse()

# sum, len, min, max
total = sum([1, 2, 3])
length = len(lst)
minimum = min([10, 30, 4])
maximum = max([10, 30, 4])
