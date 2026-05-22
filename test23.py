import random
def generate_otp():
    return random.randint(1000, 9999)
print("-----OTP Generator-----")
current_otp = generate_otp()
print("Your OTP is =", current_otp)
print("Don't share your OTP with anyone!")
def Interface(expected_otp):
    name = input("Enter your name = ")
    password = input("Enter your password = ")
    otp_input = input("Enter your given otp to verify your account = ")
    if name == "Reachon" and password == "9811" and otp_input == str(expected_otp):
        print("OTP verified successfully!")
        print(f"Welcome, {name}!")
    else:
        print("Invalid OTP. Please try again.")
Interface(current_otp)

      