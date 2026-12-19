# fact_module.py
def factorial(n):
    if n < 0:
        print("Factorial is not possible for negative numbers.")
        
    fact = 1
    
    for i in range(1, n + 1):
        fact = fact * i
    return fact
