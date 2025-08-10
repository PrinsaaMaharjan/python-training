#loop in python 

print(range(0,10,2))

for i in range(0,11):
    print(i)

#print(hello world 100)
print("hello world",0)
print("hello world",100)

for i in range(0,101):
    print("hello world",i)

#while
i=0
while(i<101):
    print("hello world",i)
    i+=1

#wap to print the even number from 0 to 100
for i in range(0,101):
    if(i%2==0):
        print(i)

#wap to print multiplication table of 7

for i in range(0,11):
   print(f"7 * {i}={i*7}")

#wap to print fibonnacci series from 0 to 100

#wap to print the sum of all the numbers from 0 to 100
sum=0
for i in range(0,101):
    sum=sum+i
    print(sum)

 

#wap to print the factorial of number of your choice
#wap to print the fizz if the number is divsible by 3,buzz if the number is divisible by 5,fizzbuzz if the number is divisible by both 3 and 5 from 0 to 100
#wap to print the reverse of number

for i in range(0,11):
    print(f"the table of{i} is :" )
    for j in range(0,11):
        print(f"{i}*{j}={i*j}")

#wap to print the pattern
# *
# **
# ***
# ****
# *****
for i in range(0,6):
    for j in range(i):
        print("*",end="")
    print()

for i in range(0,6):
    print("*"*i)

#break
for i in range(0,11):
    if(i==5):
        break
    print(i) #will print number from 0 to 4

#continue
for i in range(0,11):
    if(i==5):
     continue
print(i)

for i in range(0,11):
    pass
print("hello world")

class B:
    pass

