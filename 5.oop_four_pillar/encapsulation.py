class Employee:
    def __init__(self, name, age, salary):
        self.name = name          # Public variable
        self._age = age           # Protected variable
        self.__salary = salary    # Private variable

    # Private method to show details
    def show_details(self):
        print("Name (Public):", self.name)
        print("Age (Protected):", self._age)
        print("Salary (Private):", self.__salary)

# Creating an instance of the Employee class    
emp = Employee("Tony Stark", 22, 30000)

# public variable access
print(emp.name)

# protected variable access (not recommended but possible)
print(emp._age)

# private variable access (will raise an AttributeError)
print(emp.__salary) # --> AttributeError

# Calling the private method to show details
emp.show_details()

