class Student:
    def __init__(self, name, age):  # Constructor
        self.n = name
        self.a = age

    def details(self):
        print(f"My name is {self.n} and my age is {self.a}")

# Object creation automatically calls __init__()
s1 = Student("Gopal", 30)
s1.details()
