#Tuples
#Tuples are immutable meaning you cannot add or modify an element after creation
#They allow duplicate values
fruits=("Mangoes","Bananas","Peas")
print(fruits)
print(fruits[0])
#Negative Indexing
print(fruits[-1])
#Slicing
print(fruits[0:2])
#Looping through a tuple
for x in fruits:
    print(x)
#Checking in an element exist in a tuple
if "Mangoes" in fruits:
    print("That's it you got it")
#Concatenating Two tuples
fruits2=("Guavas", "Pineapples","Watermelon")
print(fruits + fruits2)
#Conversion of a tuple to a List
AnotherList=list(fruits)
AnotherList.append("Avacado")
print(AnotherList)
#Converson of a list into a tuple
fruits=tuple(AnotherList)
print(fruits)
fruits3=("Mangoes","Mangoes","Bananas","Avocado")
print(fruits3)
#Length of a tuple
print(len(fruits))