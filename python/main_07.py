#list comprehension in pyton -> output is a list

list1=[1,2,3,4,5]
for i in list1:
    print(i*2)

#expression -> expression for item in iterable
#expression -> expression for item in iterable if condition
output1=[i*2 for i in list1 if i%2==0]
print(output1)

#wap to print the square of even numbers from 1 to 100
output1=[i**2 for i in range(0,101) if i%2==0]
print(output1)

#wap to print the multiplication table of 7 using list comprehension
[print(f"7 * {i} = {7*i}") for i in range(1,11)]


 
#global aand local variable in python

abc=10 #global variable
def name():
    bcd=20 #local variable
    print("prinsa")
    return abc+bcd
    print(bcd)

print(name())
print(abc)

#wap to print factorial of a number using recursion

def factorial(num):
    if num==0:
        return
    else:
        return num*factorial(num-1)
  


