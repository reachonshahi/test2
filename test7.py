number = int(input("Enter a number = "))
def prime(n):
    if n <= 1:
        return False
    for i in range(2, (n**0.5) + 1):
        if n % i == 0:
            return False
    return True
if prime(number):
    print(number, "is a prime number.") 
else:    
    print(number, "is not a prime number.")    