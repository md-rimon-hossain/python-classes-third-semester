class Animal:
    def __init__(self, name):
        self.name = name
    
    def run(self):
        print(f"{self.name} is running")
        
class Dog(Animal):
    def run(self):
        print(f"{self.name} is running fast") # here we are overriding the run method of the parent class it is called polymorphism

tony = Dog("Tony")
tony.run()