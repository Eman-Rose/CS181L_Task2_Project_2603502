def calculate_grade(percentage):
    if percentage >= 85:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 65:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"

def main():
    print("=== Student Marks Calculator ===")
    student_name = input("Enter student name: ")
    num_subjects = int(input("Enter number of subjects: "))

    total_marks = 0
    max_marks = num_subjects * 100

    for i in range(1, num_subjects + 1):
        marks = float(input(f"Enter marks for subject {i} (out of 100): "))
        total_marks += marks

    percentage = (total_marks / max_marks) * 100
    grade = calculate_grade(percentage)

    print("\n--- Result Summary ---")
    print(f"Student Name : {student_name}")
    print(f"Total Marks  : {total_marks}/{max_marks}")
    print(f"Percentage   : {percentage:.2f}%")
    print(f"Grade        : {grade}")

if __name__ == "__main__":
    main()
