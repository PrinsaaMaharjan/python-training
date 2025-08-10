#error handling and exception handling 
#try,except,else,finally

print("hi")
try:
 a=int(input("number "))
 print(a)
#except ZeroDivisionError:
 #print("cannot divided by zero")
except Exception as e:
 print(e)
else:
 print("hello code works sucessfully")
finally:
 print("finally block")

print("hello world")

#wap using try,except,finally to print the number is odd or not by asking input from user

try:
 value=int(input("enter a number"))
 print(value)
except Exception as e:
 print(e)
 if (value%2!=0):
  print("number is odd")
else:
 print("number is not odd")
finally:
 print("finally block")
 
try:
 def printOdd():
  num1=int(input("enter a number: "))
  if (num1%2!=0):
   print("numbr is odd")
  else:
    print("number is not odd")
except Exception as e:
  print(e)
else:
 print("hello code works sucessfully")
finally:
 print("finally block")

printOdd()
      

 
