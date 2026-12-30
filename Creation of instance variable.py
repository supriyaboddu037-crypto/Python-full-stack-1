class Sample:
    def __init__(self, name):
        self.name = name    # Instance variable inside constructor
        
    def m1(self, age):
        self.age = age      # Instance variable inside instance method

s = Sample("Rama")
s.m1(30)
s.address = "Kakinada"      # Instance variable outside the class

print(f"My name is {s.name}, my age is {s.age}, and my address is {s.address}")
