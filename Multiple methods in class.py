class Student:
    def __init__(self, name, age):
        self.n = name
        self.a = age

    def My_name(self):
        print(f"My name is {self.n}")
        
    def My_age(self):
        print(f"My age is {self.a}")

s1 = Student("Gopal", 30)
s1.My_name()
s1.My_age()
