
name="John Doe"
print("John\nDoe")
print("John\\Doe")
print("John\tDoe")
print("hi my name is John")
print(name)
print(name[0])
print(name[0:6])
print(name[-1: -6:-1])
print(name[::-1])

one="hello world"
two="hello world"
three="HELLO WORLD"
four="12345"
print(one.upper())
print(three.lower())
print(one.title())
print(one.capitalize())
print(one.split()) #-> spilts the string into a list at each space
print(two.strip()) #-> removing leading and trailing sapces
print(one.find("world"))
print(one.count("l"))
print(three.isupper())
print(three.islower())
print(one.istitle)
print(two.isalpha())
print(four.isdigit())
print(four.isalnum())

#WAP to print if the given value is palindrome or not

value="121"
if(value == value[::-1]):
    print("palindrome")
else:
    print("not palindrome")

list1=[1,2,3,4,5,9,8,7,6]
print(list1)
print(list1.index(5))
print(list1)
list1.append(6)
print(list1)
list1.insert(0,7)
print(list1)
list1.remove(7)
print(list1)
list1.reverse()
print(list1)
list1.sort()
print(list1)
list1.sort(reverse=True)
print(list1)

tup1={1,2,3,4,5,6}
list2={1,2,3,4,5,6}
print(tup1)
print(list2)

#print(tup1.count(1))
#print(tup1.index(3))

#wap to add items in tuple by converting the tuple to list us append to add the item the item thhe provide value in tuple

tup3={1,2,3,4}
list3=list(tup3)
list3.append(5)
tup3=tuple(list3)
print(tup3)
print(type(tup3))

for i in tup3:
    print(i)
for i in list1:
    print(i)

set1={1,2,3,4,5,5,7,8,9,10,1,2,3,4,5}
print(set1)
list1.clear()
print(set1)
set1.add(11)
print(set1)
set1.remove(1)
print(set1)
set1.pop()
print(set1)
set2={5,6,7,8,9,10}
set3=set1.union(set2)
print(set3)
set4=set1.intersection(set2)
print(set4)
set5=set1.difference(set2)
print(set5)
set5.clear()
print(set5)

#wap to print the unique items in the list
list1={1,2,3,4,5,6,7,8,9,10,1,2,3,4,5}

for i in set1:
    print(i)
set2={6,7,8,9,10}
set3=list1.difference(set2)

dict1={
    "name": "John Doe",
    "age":30,
    "city":"New York" 
}
print(dict1)
print(dict1[name])
dict["name"]="prinsa"
print(dict1["name"])

print(dict.keys())
print(dict1.values())
print(dict1.items())
print(dict1.get("age"))
dict1.pop("age")
print(dict1)

dict1.update({"name":"John Doe","age":30,"city":"New York"})
print(dict1)

#wap to print the keys and values in the dict(name:"John Doe")
for keys,values in dict1.items():
    print(f"{keys}:{values}")


