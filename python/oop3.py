from abc import ABC, abstractmethod
class Teahouse(ABC):
    def processCompleted(self):
        self.order()
        self.addIngrediants()    
        self.servein()
        pass
    @abstractmethod
    def order(self):
         pass
    @abstractmethod
    def addIngrediants(self):
        pass
    @abstractmethod
    def servein(self):
        pass

class milkTea(Teahouse):
    def order(self):
        print("ordering milk tea")
   
    def addIngrediants(self):
        print("adding milk,tealeaves,sugar to milk tea")
        
    def servein(self):
        print("serve in a cup")
      

class blackTea(Teahouse):
    def order(self):
        print("ordering black tea")
    
    def addIngrediants(self):
        print("adding water,tealeaves,sugar toblack tea")
       
    def servein(self):
        print("serve in a cup")
        
class greenTea(Teahouse):
    def order(self):
        print("ordering green tea")
    
    def addIngrediants(self):
        print("adding water,greentea to green tea")
       
    def servein(self):
        print("serve in a cup")
        


user1=milkTea()
user1.processCompleted()
user2=blackTea()
user2.processCompleted()
user3=greenTea()
user3.processCompleted()

#polymorphism 

class Human:
    def walk(self):
        print("walk with 2 legs")

class Lion:
    def walk(self):
        print("walk with 4 legs") 

class Dog: 
    def walk(self):
        print("walk with 4 legs")

obj1=Human()
obj2=Lion()
obj3=Dog()

for i in [obj1,obj2,obj3]:
    i.walk()