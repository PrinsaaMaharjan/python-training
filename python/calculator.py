#calculator using function-> add,sub,div,mul,**,//,%,exit and ask the 3 input for the user 2 will be numbers 
#and 1 will be option and use recursion to call the function again and again until the user wants to exit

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

def calculator():
    print("welcome to calcultor")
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
            return calculator()
        elif option == 2:
            print(f"Result: {sub(a,b)}")
            return calculator()
        elif option == 3:
            print(f"Result: {mul(a,b)}")
            return calculator()
        elif option == 4:
            print(f"Result: {expo(a,b)}")
            return calculator()
        elif option == 5:
            print(f"Result: {div(a,b)}")
            return calculator()
    else:
        print("Exiting the calculator app")
        return
calculator()