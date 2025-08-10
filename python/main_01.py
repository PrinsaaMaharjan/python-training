print("hello world")
a=10
if True:
    pass

# single line
"this is comment"

a="HI"
print(a)
print(type(a))
b='''s
  this is a 
  string variable
b'''
print(b)
print(type(b))

print(a+b)
name="ram"
age="20"
print("my name is "+ name + "my age is "+ age)

num1=10
num2=20
print(type(num1))
print(num1+num2)
num3=10.5
num4=40
print(type(num3))
print(num3+num4)
num5=1+3j
print(num5)
print(type(num5))
print(type(True))
print(False)

noValue=None
print(noValue)
print(type(noValue))

list1=[1,2,3,4,5,True,5.5,"ram"]
print(list1)
print(list1[7])
print(type(list1))
tup1=(1,2,3,4,5,6,7,8,9,0,"ram")
print(tup1)
print(type(tup1))

set1={1,2,3,4,5,1,3,2}
print(type(set1))
print(set1)

dict1={
    "name":"ram",
    "age":"20",
    "gender":"male"

}
print(type(dict1))
print(dict)
print(dict1.values())
print(dict1.keys())
print(dict1["name"])

names= input("enter your name")
print(type(names))
print(names)

num44=int (input("enter 1st values: "))
num55=int(input("enter 2nd values: "))
print(num44+num55)
