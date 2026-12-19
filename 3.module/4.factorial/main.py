# main.py
import fact_module

num = int(input("Enter a number: "))
result = fact_module.factorial(num)
print(f"The factorial of {num} is: {result}")