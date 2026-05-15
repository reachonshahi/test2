# Create a python program for a shopping billing system. The program should ask the customer name ,how many items customer purchsed,  use a loop,(enter item name),(enter item price), (enter item quantity),calculate the amount for each item and calculate the total bill amount.Apply discount:10% if bill amount is greater then 5000 and 5% bill amount is greater then 3000. Finally print the bill with customer name, item details and total bill amount.
Customer_n = str(input("Enter customer name = "))
num_items = int(input("Enter the number of items purchased = "))
items = []
total_bill = 0
for i in range(num_items):
    item_n = str(input("Enter item name = "))
    item_p = float(input("Enter item price = "))
    item_q = int(input("Enter item quantity = "))
    item_a = item_p * item_q
    total_bill += item_a
    items.append((item_n, item_p, item_q, item_a))

if total_bill > 5000:
    discount = total_bill * 0.10
elif total_bill > 3000:
    discount = total_bill * 0.05
else:
    discount = 0

bill_after_discount = total_bill - discount
vat = bill_after_discount * 0.13
final_bill = bill_after_discount + vat
print("\nCustomer Name =", Customer_n)
print("Item Details =")

for item in items:
    print(f"Item = {item[0]}, Price = {item[1]}, Quantity = {item[2]}, Amount = {item[3]}")
print("Total Bill Amount =", total_bill)
print("Discount =", discount)
print("Bill After Discount =", bill_after_discount)
print("VAT (13%) =", vat)
print("Final Bill Amount =", final_bill)