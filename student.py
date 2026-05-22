def calculate_total (marks):
    return sum(marks)
def calculate_average (marks):
    return sum(marks) / len(marks)

def calculate_grade (grade):
    if grade >= 80:
        return 'A'
    elif grade >= 70:
        return 'B'
    elif grade >= 60:
        return 'C'
    elif grade >= 50:
        return 'D'
    else:
        return 'F'
