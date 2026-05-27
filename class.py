#Definition of a class
class Person:
    def __init__(self,name, age):
        self.name=name
        self.age=age
    def walk(self):
        print("The Person is walking towards the Gate")
    def speak(self):
        print("The Person is talking on a higher tone")
    def dance(self):
        print("The Person is dancing pop music")
    
#Object-Instance of a class
p1=Person("Stephen",21)
print(f"Your Name is {p1.name} and you are {p1.age} years old")
