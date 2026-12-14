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


def calculate_gpa(grade):
    gpa_scale = {"A": 4.0, "B": 3.5, "C": 3.0, "D": 2.0, "F": 0.0}
    return gpa_scale.get(grade, 0.0)


def get_valid_float(prompt, min_val=0.0, max_val=100.0):
    while True:
        try:
            value = float(input(prompt))
            if min_val <= value <= max_val:
                return value
            print(f"Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def main():
    print("====================================")
    print("      Student Marks Calculator      ")
    print("====================================")

    student_name = input("Enter student name: ").strip() or "Student"

    while True:
        try:
            num_subjects = int(input("Enter number of subjects: "))
            if num_subjects > 0:
                break
            print("Number of subjects must be at least 1.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    subjects = []
    for i in range(1, num_subjects + 1):
        sub_name = input(f"\nSubject {i} name: ").strip() or f"Subject {i}"
        marks = get_valid_float(f"Marks obtained in {sub_name} (0-100): ")
        subjects.append((sub_name, marks))

    total_marks = sum(m for _, m in subjects)
    max_marks = num_subjects * 100
    percentage = (total_marks / max_marks) * 100
    grade = calculate_grade(percentage)
    gpa = calculate_gpa(grade)

    print("\n====================================")
    print(f"Result Summary for {student_name}")
    print("====================================")
    for sub_name, marks in subjects:
        print(f"  - {sub_name}: {marks:.1f} / 100")
    print("------------------------------------")
    print(f"Total Marks : {total_marks:.1f} / {max_marks}")
    print(f"Percentage  : {percentage:.2f}%")
    print(f"Final Grade : {grade}")
    print(f"GPA         : {gpa:.1f}")
    print("====================================")


if __name__ == "__main__":
    main()