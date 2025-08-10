print("add",5+5)
print("sub",5-5)
print("div",5/5)
print("mul",5*5)
print("rem",5%5) #%-> reminder
print("power",5**2) # power
print("//",5.5//5.4)

#wap to print the sum of two numbers by asking input from the user
#f-> string{}
print(f"the sum of two number is {5+11}")

#num1=int (input("enter first number"))
#num2=int(input("enter second value"))
#print(num1+num2)



a=10
print(a)
a+=10
print(a)
a-=2
print(a)
a//=5
print(a)
a*=6
print(a)
a /=2
print(a)
a %=2
print(a)

print(5==5)
print(5>5)
print(5<5)
print(5>=5)
print(5<=5)
print(5!=4)

#and
print(True and False)
print(True and True)
print(False and False)
print(False and True)

#or 
print(True or False)
print(True or True)
print(False or False)
print(False or True)

#not
print(not True)
print(not False)

a=20
b="20"
print(a is b)
print(a is not b)

list1= [1,2,3,4]
print(4 in list1)
print(5 in list1)

print(5&4)
print(5|5)
print(5^6)

age=2
print("above 18" if (age>18) else "below 18")

#wap to print the number is odd or not asking input from the user
value=int(input("enter number"))
print("odd" if (value%2!=0) else "even")

#wap to print if the user can drive or not
age=30
print("can drive"if (age>=21)else "cannot drive")

if (value%2 !=0):
    print("given value is odd")
elif(value==0):
   print("given value is zero")
elif(value>90):
    print("given value is above 90")  
else:
    print("given value is even")


#wap to print if the given value is fizz,buzz or fizzbuzz conditions are
# fizz-> number divide by 3
# buzz-> number divide by 7  
# fizzbuzz -> number divide by both 3 and 7  

value1=21
if(value1%3==0):
   print("fizz")
elif(value1%7==0):
    print("buzz")
elif(value1%3==0 and value%7==0):
    print("fizzbuzz")    

day="tuesday"
match(day):
    case "sunday":
        print("its sunday")
    case "monday":
        print("its monday")
    case "friday":
        print("its friday") 
    case _:
        print("none of the above")      

   
   