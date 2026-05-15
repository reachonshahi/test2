a = float(input("Enter the value of A = "))
b = float(input("Enter the value of B = "))

def add(a, b):
    return a + b
print("Sum =", add(a, b))

def subtract(a, b):
    return a - b
print("Difference =", subtract(a, b))

def multiply(a, b):
    return a * b
print("Product =", multiply(a, b))

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Math Error!"

print("Division =", divide(a, b))