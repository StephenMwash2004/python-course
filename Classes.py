#Parent Class
class Myclass:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def walk(self):
        print("The Person is walking towards the gate")

#Object1
class Student(Myclass):
    def __init__(self, name, age):
        super().__init__(name, age)
    def walk(self):
        print("The Student is walking towards the class")
p1=Myclass("Amos",21)
print(p1.name)
print(p1.age)
p1.walk()
#Object2
p2=Myclass("Stephen",22)
print(p2.name)
print(p2.age)

student=Student("Mercy", 19)
print(student.name)
print(student.age)
student.walk()