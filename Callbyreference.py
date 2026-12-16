def modify_list(x):
    x.append(100)
    print("Inside function:", x)

a = [1, 2, 3]
modify_list(a)
print("Outside function:", a)
