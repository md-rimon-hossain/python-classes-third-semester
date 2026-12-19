import math
class TriangleArea:
    def __init__(self, a, b, c):
        
        if (a + b > c) and (a + c > b) and (b + c > a):
            s = (a + b + c) / 2
            area = math.sqrt(s * (s - a) * (s - b) * (s - c))
            print("The area of the triangle is:", area)
        else:
            print("The given sides do not form a valid triangle.")

a = float(input("Enter value of side a: "))
b = float(input("Enter value of side b: "))
c = float(input("Enter value of side c: "))
obj = TriangleArea(a, b, c)