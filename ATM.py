def withdraw_money():
    users = {
        "Reachon": {"pin": 9123, "balance": 15000},
        "Daniyal": {"pin": 1322, "balance": 20000}
    }

    name = input("Enter name = ")

    if name in users:
        pin = int(input("Enter PIN = "))
        if pin == users[name]["pin"]:
            print("Balance:", users[name]["balance"])
            amount = float(input("Enter amount to withdraw = "))
            if amount <= users[name]["balance"]:
                users[name]["balance"] -= amount
                print("Withdraw successful.")
                print("Remaining balance =", users[name]["balance"])
            else:
                print("Insufficient balance.")
        else:
            print("Incorrect PIN.")
    else:
        print("User not found.")
print("Thank you for using the ATM.")
withdraw_money()

      