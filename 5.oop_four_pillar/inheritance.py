
# Super Class (Parent)
class Parent:
    def show_parent(self):
        print("This is the parent class method")

# Subclass (Child)
class Child(Parent):
    def show_child(self):
        print("This is the child class method")

c = Child()
c.show_parent()  # called the method of the parent class
c.show_child()   # called the method of the child class