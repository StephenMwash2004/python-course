#Dictionaries-Used to store data values in key:value pairs
#A dictionary is ordered,changeable and does not allow duplicate values
#Dictionaries are written with curly brackets
thisDict1={
    "Brand":"Ford",
    "Model":"Mustang",
    "Year":1964
}
print(thisDict1)

#Return the Length
print(len(thisDict1))

#Accesing an item in the dict
thisDict2={
    "Brand":"Ford",
    "Model":"Mustang",
    "Year":1964
}
print(thisDict2['Brand'])
#Returns a List of all the Keys in a dict
print(thisDict2.keys())
#Returns a List of all the values in a dict
print(thisDict2.values())

#Change dictionary items
thisDict3={
    "Brand":"Ford",
    "Model":"Mustang",
    "Year":1964
}
thisDict3['Year']=2018
print(thisDict3)

#Update a Dictionary
thisDict4={
    "Brand":"Ford",
    "Model":"Mustang",
    "Year":1964
}
thisDict4.update({"Year":2022})
print(thisDict4)

#Adding Items
thisDict5={
    "Brand":"Ford",
    "Model":"Mustang",
    "Year":1964
}
thisDict5['Color']='red'
print(thisDict5)
#Add items with the update method-if the key doesn't exist the item will be added
thisDict6={
    "Brand":"Ford",
    "Model":"Mustang",
    "Year":1964
}
thisDict6.update({'Price':5000})
print(thisDict6)

#Remove Dictionary Items-Pop method
thisDict7={
    "Brand":"Ford",
    "Model":"Mustang",
    "Year":1964
}
thisDict7.pop('Brand')
print(thisDict7)
#Remove Dictionary Items-Popitem Method
thisDict8={
    "Brand":"Ford",
    "Model":"Mustang",
    "Year":1964
}
thisDict8.popitem()
print(thisDict8)
thisDict8.clear()
print(thisDict8)

#Loop Dictionaries
thisDict9={
    "Brand":"Ford",
    "Model":"Mustang",
    "Year":1964
}
#Removes the dict Keys
for x in thisDict9.keys():
    print(x)
#Removes the dict values
for x in thisDict9.values():
    print(x)
#Loop through both keys and values by using the items method
for x,y in thisDict9.items():
    print(x,y)

#Copy Dictionaries
thisDict10={
    "Brand":"Ford",
    "Model":"Mustang",
    "Year":1964
}
thisDict11=thisDict10.copy()
print(thisDict11)