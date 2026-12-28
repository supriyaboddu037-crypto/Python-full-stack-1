class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __repr__(self):
        print("__repr__ method executes")
        return f"My name is {self.name} and my age is {self.age}"
    
    def __str__(self):
        print("__str__ method executes")
        return f"My name is {self.name} and my age is {self.age}"

s1 = Student("Ram", 30)
print(s1)
