students = {}


def calculate_grade(avg):
    if avg >= 75:
        return "A"
    elif avg >= 65:
        return "B"
    elif avg >= 50:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return 

def add_student():
    student_id = input("Enter Student ID: ")

    if student_id in students:
        print("Student already exists!")
        return

    name = input("Enter Full Name: ")
    class_name = input("Enter Class: ")

    subjects = {}
    for i in range(3):
        subject = input(f"Enter subject {i+1} name: ")
        while True:
            try:
                marks = int(input(f"Enter marks for {subject}: "))
                if 0 <= marks <= 100:
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")
        subjects[subject] = marks

    students[student_id] = {
        "name": name,
        "class": class_name,
        "subjects": subjects
    }

    print("Student added successfully!")


def view_all_students():
    if not students:
        print("No students found.")
        return

    print("\n--- All Students ---")
    for sid, info in students.items():
        print(f"ID: {sid} | Name: {info['name']}")


def view_student_report():
    student_id = input("Enter Student ID: ")

    if student_id not in students:
        print("Student not found.")
        return

    student = students[student_id]
    subjects = student["subjects"]

    print("\n--- Student Report ---")
    print("Name:", student["name"])
    print("Class:", student["class"])

    total = 0
    for subject, marks in subjects.items():
        print(f"{subject}: {marks}")
        total += marks

    average = total / len(subjects)
    grade = calculate_grade(average)

    print("Total Marks:", total)
    print("Average:", round(average, 2))
    print("Grade:", grade)


def update_marks():
    student_id = input("Enter Student ID: ")

    if student_id not in students:
        print("Student not found.")
        return

    subject = input("Enter subject to update: ")

    if subject not in students[student_id]["subjects"]:
        print("Subject not found.")
        return

    while True:
        try:
            new_marks = int(input("Enter new marks: "))
            if 0 <= new_marks <= 100:
                break
            else:
                print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")

    students[student_id]["subjects"][subject] = new_marks
    print("Marks updated successfully!")


def delete_student():
    student_id = input("Enter Student ID to delete: ")

    if student_id in students:
        del students[student_id]
        print("Student deleted successfully!")
    else:
        print("Student not found.")

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. View Student Report")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_all_students()
    elif choice == "3":
        view_student_report()
    elif choice == "4":
        update_marks()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")
