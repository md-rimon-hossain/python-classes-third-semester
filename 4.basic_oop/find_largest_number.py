class LargestNumber:
    def __init__(self, a, b, c):
        if (a>b) and (a>c):
            print(a,"is the largest number")
        elif (b > c):
            print(b,"is the largest number")
        else:
            print(c,"is the largest number")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

obj = LargestNumber(a,b,c)