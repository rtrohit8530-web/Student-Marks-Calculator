
print("===================================")
print("     STUDENT MARKS CALCULATOR")
print("===================================")

# Student details
name = input("Enter student name: ")
roll_number = input("Enter roll number: ")

# Enter subject marks
print("\nEnter marks out of 100")

try:
    python = int(input("Python marks: "))
    maths = int(input("Maths marks: "))
    english = int(input("English marks: "))
    physics = int(input("Physics marks: "))
    chemistry = int(input("Chemistry marks: "))

    # Validate marks
    marks = [python, maths, english, physics, chemistry]

    if any(mark < 0 or mark > 100 for mark in marks):
        print("\nInvalid marks! Enter marks between 0 and 100.")

    else:
        # Calculate total and percentage
        total = sum(marks)
        percentage = (total / 500) * 100

        # Calculate grade
        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 40:
            grade = "D"
        else:
            grade = "F"

        # Check pass or fail
        if all(mark >= 35 for mark in marks):
            result = "PASS"
        else:
            result = "FAIL"

        # Display result
        print("\n========== FINAL RESULT ==========")
        print("Student Name:", name)
        print("Roll Number:", roll_number)
        print("----------------------------------")
        print("Total Marks:", total, "/ 500")
        print("Percentage:", round(percentage, 2), "%")
        print("Grade:", grade)
        print("Result:", result)
        print("==================================")

except ValueError:
    print("\nError: Please enter numbers only for marks.")
