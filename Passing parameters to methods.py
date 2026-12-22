class Student:
    marks = 10
    def sample(self, name, age):
        print(f"My name is {name}, my age is {age} and marks are {Student.marks}")

s1 = Student()
print(s1.marks)
s1.sample("Gopal", 30)
