n = int(input("Enter number of students = "))

students = []

for i in range(n):
    print()
    print("Enter details for student", i + 1)
    
    name = input("Enter name = ")
    eng = float(input("Enter marks of English = "))
    math = float(input("Enter marks of Math = "))
    com = float(input("Enter marks of Computer = "))
    
    total = (eng + math + com)
    per = total / 3
    
    students.append([name, eng, math, com, total, per])

print()
print("Student Details =")
for s in students:
    print("Name =", s[0])
    print("Marks =", s[1], s[2], s[3])
    print("Total =", s[4])
    print("Percentage =", s[5])
    print("-------------------")
    print(f"Percentage = {per:.2f}")
    print(type(per))


if n > 0:
    high = students[0][5]
    topper = students[0][0]

    for s in students:
        if s[5] > high:
            high = s[5]
            topper = s[0]

    print()
    print("Highest Percentage =", high)
    print("Topper =", topper)
else:
    print()
    print("No student data entred.")
