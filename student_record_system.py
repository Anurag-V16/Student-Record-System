students = []

def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"


def add_student():
    roll = input("Enter Roll Number: ")

    for s in students:
        if s["roll"] == roll:
            print("Roll number already exists!")
            return

    name = input("Enter Name: ")

    marks = []
    for i in range(1, 6):
        m = float(input(f"Enter marks for subject {i}: "))
        marks.append(m)

    total = sum(marks)
    avg = total / 5
    grade = calculate_grade(avg)

    student = {
        "name": name,
        "roll": roll,
        "marks": marks,
        "total": total,
        "average": avg,
        "grade": grade
    }

    students.append(student)
    print("Student added successfully!\n")


def view_students():
    if not students:
        print("No students found.\n")
        return

    for s in students:
        print("\n----- Student Details -----")
        print("Name:", s["name"])
        print("Roll:", s["roll"])
        print("Marks:", s["marks"])
        print("Total:", s["total"])
        print("Average:", round(s["average"],2))
        print("Grade:", s["grade"])


def search_student():
    roll = input("Enter roll number to search: ")

    for s in students:
        if s["roll"] == roll:
            print("\nStudent Found")
            print(s)
            return

    print("Student not found.\n")


def class_stats():
    if not students:
        print("No data available.\n")
        return

    totals = [s["total"] for s in students]
    class_avg = sum(totals) / len(students)

    highest = max(students, key=lambda x: x["total"])
    lowest = min(students, key=lambda x: x["total"])

    print("\n--- Class Statistics ---")
    print("Total Students:", len(students))
    print("Class Average:", round(class_avg,2))
    print("Highest Scorer:", highest["name"], highest["total"])
    print("Lowest Scorer:", lowest["name"], lowest["total"])


def menu():
    while True:
        print("""
===== Student Record Menu =====
1. Add Student
2. View Students
3. Search Student
4. Class Statistics
5. Exit
""")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            class_stats()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice")


menu()