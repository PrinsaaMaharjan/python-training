def hello():
    print("hello world")

hello()
hello()

def printName(name):
    print(f"hello world {name}")

printName("ram")
printName("prinsa")

#return statement
def add(a,b):
    return a+b
print(add(2,3)) 

#no parameter but return statement
name="hari"
def getinfo():
    return f"hello world{name}"
print(getinfo())

printName("ram")

#function types return,no return ->4
#1.no parameter,no return ->hello()
#2.parameters,no return-> printName()
#3. no parameter,return->getinfo()
#4.paramter,return->add(a,b)

#parameter type in python fun
#1. default parameter

def defaultParameters(a=0,b=30):
    print(a+b)
defaultParameters() #uses default value
defaultParameters(10) #a=10
defaultParameters(10,20) #uses provided values

#wap to print the power of two numbers using default parameter

def defaultnumber(a=8,b=2):
    print(pow(a,b))
    print(a**b)
defaultnumber()
defaultnumber(2,3)

#2.positional parameter

def normalFun(name,age):
    print(f"my name is {name} and age is{age}")
normalFun(name="prinsa",age=25)

    
#3. args parameter -> multiple arguments


# 4. **kwargs parameter

def abc(*args,**kwargs):
    print(args)
    print(kwargs)
abc("kathmandu","butwal","palpa", name="prinsa",age=25)

#wap to use all parameter types in single function

def abc(a,b, c =30,*args,**kwargs):
    print(f"a:{a},b:{b},c:{c}")
    print("additional agrs:",args)
    print("keyword agrs:",kwargs)
abc(10,20,30,40,50,name= "hari",age=25,gender="male")

#ef-> lambda function ->anonymous function()
x= lambda :22
print(x())
adds= lambda a,b:a+b
print(adds(10,20))

#wap to print the givem value is odd or even using lambda function

value=int(input("enter number"))
number= lambda :value
print("odd" if (value%2!=0) else "even")

#recursion ->functioon calling itself

def rec(n):
    if n ==0:
        return 0
    else:
     return n + rec(n-1)
#996
print(rec(10))