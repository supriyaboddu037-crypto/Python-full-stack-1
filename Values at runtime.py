class Student:
    def __init__(self):
        print("Inside constructor, self address:", id(self))
        self.n = input("Enter your name: ")
        self.a = int(input("Enter your age: "))

    def details(self):
        print(f"My name is {self.n} and my age is {self.a}")

s1 = Student()
print("Outside constructor, s1 address:", id(s1))
s1.details()
