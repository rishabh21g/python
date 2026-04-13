# OOPS Object Oriented Programming

# It is a method of programmming where we create objects

#that contain both data as well as fuctions associated with it, for better structure and reusability of code.    
class Person:
    # All classes have a built-in method called __init__(), which is always executed when the class is being initiated.

    def __init__(self , firsName ,lastName , age):
        self.name = firsName
        self.surname = lastName
        self.age = age

    def greet(self):
        print("Hello my name is " + self.name)

    def printFullName(self):
        print("My full name is " + self.name + " " + self.surname)


# The self parameter is a reference to the current instance of the class.

# It is used to access properties and methods that belong to the class.

class Engineer(Person):
    def __init__(self, firsName, lastName, age, favlang , techstack):
        super().__init__(firsName, lastName, age)
        self.favlang = favlang
        self.techstack = techstack
    def currentTechStack(self):
        print(self.techstack)
        
# p1 = Person("Rishabh", "Gupta" , 23)
# print(p1.name)
# # p1.greet() 
# p1.printFullName()   

e1 = Engineer("Rishabh" , "Gupta" , 23 , "Golang" , "Mern with GO")
print(e1.favlang)
e1.printFullName()
e1.currentTechStack()
