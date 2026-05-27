#Python Lists-Used to store multiple values in a single variable
#List items are ordered, Changeable and allow Duplicates

#Create a List
List=['Apples','Banana','Cherry','Apples']

#Append Methods-adds an element at the end of a list
List.append("Mangoes")

#Looping over a List
for x in List:
    print(x)

#Checking if a List item is in the List
AnotherList=['Apples','Banana','Cherry','Apples']
if 'Apples' in AnotherList:
    print("Wow,you got it right")

#Accessing and updating a List item through an index
List[0]="Pineapples"

#Negative indexing-removes the last item of a List
print(List[-2])

#Find the Length of a List
print(len(List))

#List Type
print(type(List))

#Range of Values

#Insert Method-inserts List item at a specified index or position
thisList=['Guavas','Peas','Strawberry',True,21,5.7]
thisList.insert(2,"Coliander")

print(thisList)

#extend-Append another List into your current List
List1=['Apples','Guavas','Sukumawiki','Cabbages']
List2=['Potatoes','Oranges','Avocado','Chillies']
List1.extend(List2)
print(List1)

#Remove List Items at a specified index or position
List3=['Apples','Guavas','Sukumawiki','Cabbages']
List3.remove(List3[2])
print(List3)

#Pop Method-Removes List item at a specified position or index.If no specified index it removes the last list item
List4=['Apples','Guavas','Sukumawiki','Cabbages']
List4.pop(2)
print(List4)

#Clear Method-clears the content of the List but the List still remains
List5=['Apples','Guavas','Sukumawiki','Cabbages']
List5.clear()
print(List5)

#Join Two List
names1=['Stephen','Amos','Winnie','Mercy','Daniel']
names2=['Veronica','Abigael','John','Emmanuel','Lucy']
#Concatenation Operator
names3=names1+names2
print(names3)

#Copy Lists
names4=['Stephen','Amos','Winnie','Mercy','Daniel']
names5=names4.copy()
print(names5)

#Sort- Sorts Alphanumerically in ascending order by default
names6=['Stephen','Amos','Winnie','Mercy','Daniel']
names6.sort()
print(names6)
#sort reverse-descending order
names6.sort(reverse=True)
print(names6)