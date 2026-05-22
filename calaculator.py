a = int(input("Enter first number = "))
b = int(input("Enter second number = "))
def add (a,b):
    return a+b
def multiply (a,b):
    return a*b
def subtract (a,b):
    return a-b
def divide (a,b):
    if b == 0:
        return "MATH ERROR."
    return a/b