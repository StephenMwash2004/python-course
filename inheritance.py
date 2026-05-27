#Inheritance is where the child class inherits properties and methods of the parent class
#Parent Class
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def walk(self):
        print(f"{self.name} is walking towards the gate")
#Child class
class Student(Person):
    def __init__(self,name, age):
        super().__init__(name, age)
        self.name=name
        self.age=age
    def walk(self):#Polymorphism- where the function name is the same as the function in a parent class but different functionalities
        print(f"{self.name} is walking towards the class")

p1=Person("Stephen", 21)
print(p1.name)
print(p1.age)
p1.walk()

student=Student("Abigael",18)
print(student.name)
print(student.age)
student.walk()