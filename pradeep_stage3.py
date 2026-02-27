# Stage 3: Student Grade Calculator
def grade_calculator():
    # Input Section
    name = input("Enter student name: ")
    subject1 = float(input("Enter marks for Subject 1: "))
    subject2 = float(input("Enter marks for Subject 2: "))
    subject3 = float(input("Enter marks for Subject 3: "))

    # Calculation Section
    total_marks = subject1 + subject2 + subject3
    percentage = (total_marks / 300) * 100

    # Grade Logic Section (if-elif-else)
    if percentage >= 75:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 40:
        grade = "C"
    else:
        grade = "F"

    # Output Section
    print("-" * 20)
    print(name)
    print(f"Total: {total_marks}/300")
    print(f"Percentage: {percentage:.1f}%")
    print(f"Grade: {grade}")

# Run the program
grade_calculator()

