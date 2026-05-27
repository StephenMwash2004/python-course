class Person:
    def __init__(self,name,age):
        self.name=name
        self.__age=age
    def get_age(self):
        return self.__age
    def set_age(self,age):
        self.__age=age
p1=Person("Stephen", 21)
print(p1.name)
print(p1.get_age)
p1.set_age(26)
print(p1.get_age)