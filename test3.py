pin = "1234"
amount = 3000

pin = str(input("Enter your pin number = "))
withdrawal = float(input("Enter amount to withdraw = "))

while pin != pin:
    print("Try again.")
    pin = input("Enter your pin number = ")

while withdrawal > amount :
    print("Amount exceeds the limit. Try again.")
    withdrawal = float(input("Enter amount to withdraw = "))
print("Withdrawal successful.")     