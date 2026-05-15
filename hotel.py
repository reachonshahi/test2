# Hotel Management System
guests = []
rooms = {
    "Single": 10000,
    "Double": 18000,
    "Suite": 30000
}

def show_rooms():
    print("\nAvailable Room Types:")
    for room_type, price in rooms.items():
        print(f"- {room_type} Room : Rs{price} per night")


def add_guest():
    name = input("\nEnter the new Guest's name = ")
    show_rooms()

    room_choice = input("\nWhich type of room is the guest trying to rent ? = ").title()

    if room_choice in rooms:

        guest = {
            "name": name,
            "room": room_choice,
            "price": rooms[room_choice]
        }

        guests.append(guest)

        print("\nGuest added successfully!")
        print(f"Name = {name}")
        print(f"Room Type = {room_choice}")
        print(f"Price = Rs{rooms[room_choice]}")

    else:
        print("\nInvalid room type selected!")


def show_guests():
    if len(guests) == 0:
        print("\nNo guests found.")
    else:
        print("\nGuest List:")
        for guest in guests:
            print(f"- {guest['name']} - {guest['room']} Room - Rs{guest['price']}")

def remove_guest():
    if len(guests) == 0:
        print("\nNo guests to remove.")
        return

    show_guests()

    guest_name = input("\nEnter the guest name to remove = ").title()

    for guest in guests:
        if guest["name"].title() == guest_name:
            guests.remove(guest)
            print(f"\n{guest_name} has been removed successfully!")
            return

    print("\nGuest not found.")


while True:
    print("\n===== HOTEL MANAGEMENT SYSTEM =====")
    print("1. Add Guest")
    print("2. View Guests")
    print("3. Remove Guest")
    print("4. Exit")

    choice = input("Enter your choice = ")

    if choice == "1":
        add_guest()

    elif choice == "2":
        show_guests()

    elif choice == "3":
        remove_guest()

    elif choice == "4":
        print("\nThank you for using the Hotel Management System.")
        break

    else:
        print("\nInvalid choice! Please try again.") 