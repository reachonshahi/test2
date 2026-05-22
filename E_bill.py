def electricity_bill(unit):
    if unit <= 100:
        return unit * 5
    elif unit <= 200:
        return (100 * 5) + (unit - 100) * 8
    else:
        return (100 * 5) + (100 * 8) + (unit - 200) * 10
print("-----Electricity Bill Calculator-----")
unit = int(input("Enter the number of units = "))
bill = electricity_bill(unit)
print("The electricity bill is Rs.", bill)

      