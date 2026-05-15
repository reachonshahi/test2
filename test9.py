number = int(input("Enter a number = "))
def even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"
print(number, "is", even_odd(number))