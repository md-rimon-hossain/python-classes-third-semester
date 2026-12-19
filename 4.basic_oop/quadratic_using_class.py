import math

class Quadratic:
    def __init__(self, a, b, c):
    
        d = b**2 - 4*a*c
        
        if d < 0:
            print("Roots are not possible")
        else:
            r1 = (-b + math.sqrt(d)) / (2*a)
            r2 = (-b - math.sqrt(d)) / (2*a)
            print("r1 = ", r1)
            print("r2 = ", r2)
            
            

a = int(input("Enter value of a:"))
b = int(input("Enter value of b:"))
c = int(input("Enter value of c:"))

obj = Quadratic(a,b,c)
