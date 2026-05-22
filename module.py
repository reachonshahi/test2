import student
marks = [85, 75 ,90]
total = student.calculate_total(marks)
average = student.calculate_average(marks)
grade = student.calculate_grade(average)
print(f"Total Marks = {total}")
print(f"Average Marks = {average}")  
print(f"Grade = {grade}")

