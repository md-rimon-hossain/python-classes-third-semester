# creating a class
class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll
        
    def display(self):
        print("Name:", self.name)
        print("Roll:", self.roll)

# creating an object of the class
s1 = Student("Peter parker", 101)

# calling the method of the class
s1.display()