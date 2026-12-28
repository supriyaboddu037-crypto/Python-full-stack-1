class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __repr__(self):
        return f"My name is {self.name} and my age is {self.age}"
    
    def __str__(self):
        return f"My name is {self.name} and my age is {self.age}"

s1 = Student("Ram", 30)
s2 = Student("Gopal", 25)

print(s1)  # Uses __str__
print(s2)  # Uses __str__

StudentList = [Student("Ram", 30), Student("Gopal", 25)]
print(StudentList)  # Uses __repr__ for list elements
