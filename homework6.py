name = str(input("Enter your name = "))
marks = int(input("Enter your percentage = "))
def grade(marks):
    if marks >= 80:
        return "Distinction"
    elif marks >= 60:
        return "First Division"
    elif marks >= 50:
        return "Second Division"
    elif marks >= 40:
        return "Third Division"
    else:
        return "Fail"
print("Name = ", name)
print(grade(marks))