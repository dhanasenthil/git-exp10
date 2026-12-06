
# Student Marks Calculator

def calculate_total(marks):
    return sum(marks)


def calculate_average(marks):
    return sum(marks) / len(marks)


def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


# Main program
if __name__ == "__main__":
    marks = [85, 90, 80, 75, 95]

    total = calculate_total(marks)
    average = calculate_average(marks)
    grade = calculate_grade(average)

    print("Student Marks Calculator")
    print("------------------------")
    print("Marks:", marks)
    print("Total Marks:", total)
    print("Average:", average)
    print("Grade:", grade)
