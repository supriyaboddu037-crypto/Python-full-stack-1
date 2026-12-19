def printme(*names):  
    print("Type:", type(names))  
    print("Names are:")  
    for name in names:  
        print(name)

printme("john", "David", "smith", "nick")
