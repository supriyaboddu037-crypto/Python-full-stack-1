class Sample:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
        if self.age < 18:
            self.status = "Minor"
        else:
            self.status = "Adult"
        
    def m1(self, new_name, address):
        self.name = new_name         # Modified inside instance method
        self.address = address       # Created inside instance method

s = Sample("Rama", int(input("Enter the age: ")))
s.m1("Raju", "Kakinada")
s.address = "Rajahmundry"            # Modified outside the class
print(f"My name is {s.name}, my age is {s.age}, status is {s.status}, and address is {s.address}")
