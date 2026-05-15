Fruits = ["apple", "banana", "pears", "oranges"]
Fruits.append("guava")
print(Fruits)
Fruits.remove("banana")
print(Fruits)
Fruits = input("Enter the name of fruits seperated by comma = ").split(",")
print(Fruits)
n = int(input("how many fruits? ="))
for i in range (n):
    Fruit = input(f"enter a fruit {i+1} =")
    Fruits.append(Fruit)
print(Fruits)
Fruits.sort()
print(Fruits) 











