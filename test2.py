marks = [int(input("Enter a mark of english = ")), int(input("Enter a mark of math = ")), int(input("Enter a mark of science = "))]
total = sum(marks)
per = total / len(marks)
print(total)
print(per)
if any (mark < 32 for mark in marks):
    print("Fail")
elif per >= 80:
    print("first division")
elif per >= 60:
    print("second division") 
else:
    print("third division") 
