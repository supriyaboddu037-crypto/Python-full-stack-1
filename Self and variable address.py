class Student:
    def __init__(self):
        print("Address of self:", id(self))

s1 = Student()
print("Address of s1:", id(s1))
