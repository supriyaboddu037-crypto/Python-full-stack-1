class Student:
    '''marks → property (variable) 
       sample() → behavior (method)'''
    marks = 10
    
    def sample(self):  
        print("Hello World")

# Creating an object using class
s1 = Student()
print(s1.marks)
s1.sample()
