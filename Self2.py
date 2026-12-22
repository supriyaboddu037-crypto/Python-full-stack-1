class Student:
    def __init__(x, name, age):   # 'x' used instead of 'self'
        x.n = name
        x.a = age
    def details(x):
        print(f"My name is {x.n} and my age is {x.a}")

s1 = Student("Gopal", 30)
s1.details()
