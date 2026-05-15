def staff_management_system():
    staff_list = []

    while True:
        name = input("Enter staff name = ")
        position = input("Enter staff position = ")

        staff_list.append({'name': name, 'position': position})
        print("Staff added successfully!")

        again = input("Add another staff? (yes/no): ")
        if again.lower() != "yes":
            break

    return staff_list

staff_data = staff_management_system()

print("\nAll staff:")
for s in staff_data:
    print(s)

print("\nTotal staff=", len(staff_data))

positions = {}
for s in staff_data:
    
    pos = s['position']
    if pos in positions:
        positions[pos] = 1 + positions[pos]
    else:
        positions[pos] = 1

print("\nStaff by position=")
for pos, count in positions.items():
    print(pos, "=", count)