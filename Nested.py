def outer_fun():
    print("Inside outer function")
    def inner_fun():
        print("Inside inner function")
    inner_fun()
    
outer_fun()
# inner_fun()  ❌ Error
