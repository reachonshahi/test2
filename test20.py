students = {"avril": {"math": 80, "science": 75},
            "bishal": {"math": 90, "science": 85}}
for name, subjects in students.items():
    total = 0
    print("student :", name) 
    for subject, marks in subjects.items():  
        print(subject, "=", marks)
        total += marks
    print("total marks of", name,"=" , total)
    print()