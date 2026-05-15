Name = input("Enter your name = ")
print("Welcome", Name, "make your mark sheet here.")
Subjects = ["english","math","science","nepali","computer"]
Marks = []
for subject in range(len(Subjects)):
    subject = Subjects[subject]
    mark = int(input("Enter the marks of " + subject + " = "))
    Marks.append(mark)
total = sum(Marks)
print("Total marks of", Name, "is", total)
per = (total / (len(Subjects) * 100)) * 100
print("Percentage of", Name, "is", per)
if all(mark >= 30 for mark in Marks):
    print(Name, "is Pass.")

    if per >= 90:
        print(Name, "Has got Distinction.")
    elif per >= 70:
        print(Name, "Has got First division.")
    elif per >= 50:
        print(Name, "Has got Second division.")
    elif per >=30:
        print(Name, "Has got Third division.")
    else:
        print(Name, "Has got NG.")    

    if per >= 90:
        print(Name, "Congratulations.")
    elif per >= 70:
        print(Name, "Good job.")
    elif per >= 50:
        print(Name, "Nice.")
    else:
        print(Name, "You can do better.")

else:
    print(Name, "is Fail.")

