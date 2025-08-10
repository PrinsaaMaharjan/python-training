#oop->object oriented prorogramming
#programming paradigm based on the concept of program
#class,objects,methods,attributes,decorators,constructor,magic/dunder methods
# 4 pillars-> inheritance,encapsulation,polymorphism,abstraction
#class-> building block of class,blueprint for creating objects
 
class abc:
    #class attributes/properties/variables,methods and constructor
    name="ram"
    age=20
    gender="male"

    def printDetails(self):
        print(f"name:{self.name},age:{self.age},gender:{self.gender}")

    def add(self,a,b):
        return a+b
    
#object-> instance of class,contains attributes and methods
one=abc()
print(one.name) #ram
one.name="hari"
print(one.name) #hari
print(one.age)
print(one.gender)

#calling method
one.printDetails() #name:ram,20,male
print(one.add(10,20)) #returns 20

three=abc()
print(three.name)

#wap to create a class named car with attributes like name,model,year and methods like start,stop 
#display them

class car:

    
    #constructor method->magic method_,run when the object is created,1 constructor per class
    def __init__(self,name,model,year):
     self.name=name
     self.model=model
     self.year=year
     print("car object created")
    def start(self):
        print("car started")
    def stop(self):
        print("car stopped")
    def printDetails(self):
        print(f"name:{self.name},model:{self.model},year:{self.year}")

my_car=car("abc","xyz",2005)
my_car.printDetails()
my_car.start()
my_car.stop()

my_car2=car("def","uvw",2006)
my_car2.printDetails()
my_car2.start()
my_car2.stop()

#wap to create a class named student with attributes like name,age,and methods like study,attend_class,
#and display_info using constructor

#class student:
#    def __init__(self, name, age):
 #       self.name=name
 #       self.age=age
 #       print("student object created")
 #       def study(self):
 #         print("study operation start")
 #    def attend_class(self):  #       print("class attended")
 #  def display_info(self):
 #    print(f"name:{self.name},age:{self.age}")

#my_student=student("ram",20)
#my_student.display_info()
#my_student.study()
#my_student.attend_class()

#decoraters 
    

class Ones:
    two="This is a class variable"

#normal method
def one(self):
        print(f"this is method one {self.two}")

#class method
@classmethod
def two(cls):
    print(f"class methods: {cls.two}")

#static method
@staticmethod
def threes(a,b):
    print(f"ststic method: {a+b} ")

Ones.twos()
Ones.threes(10,20)

#wap to create a class named student with attributes like name,age and methods like study,attend_class
#and display_info using constructor and decorators


def add_five(func):
    def wrapper(*args, **kwargs):
        result=func(*args,**kwargs)
        return result+5
    return wrapper

@add_five
def add_numbers(a,b,c):
    return a+b+c
print(add_numbers(10,20,30))