
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def expo(a,b):
    return a**b
def div(a,b):
    return a%b
while True:
    print("welcome to calculator")
    print("1.add")
    print("2.subtract")
    print("3.multiply")
    print("4.exponent")
    print("5.divide")
    print("6.exit")

    option=int(input("enter your choice: "))
    list_of_option=[1,2,3,4,5,6]
    if option in list_of_option:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        if option== 1:
            print(f"Result: {add(a,b)}")
           
        elif option == 2:
            print(f"Result: {sub(a,b)}")
            
        elif option == 3:
            print(f"Result: {mul(a,b)}")
          
        elif option == 4:
            print(f"Result: {expo(a,b)}")
           
        elif option == 5:
            print(f"Result: {div(a,b)}")
           
    else:
        print("Exiting the calculator app")
        
calculator()