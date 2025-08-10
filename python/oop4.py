#__init__-> constructor
# __len__ -> length
#__str__ ->

class One:
    def __init__(self,name,age):
        self.name=name
        self.gae=age

    def __str__(self):
        return f"Name:{self.name}\Age;{self.age}"
    def __len__(self):
        return len(self.name)
    
        one=One("prinsa","20")
        print(len(one))