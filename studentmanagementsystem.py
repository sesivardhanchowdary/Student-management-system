# Student Management System using Python Data Structures

students = {}  # {roll_no: {"name": str, "age": int, "marks": {subject: mark}}}


def add_student():
    roll = input("Enter Roll Number: ")
    if roll in students:
        print("❌ Student already exists!")
        return
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    students[roll] = {"name": name, "age": age, "marks": {}}
    print("✅ Student added successfully!")


def add_marks():
    roll = input("Enter Roll Number: ")
    if roll not in students:
        print("❌ Student not found!")
        return
    subject = input("Enter Subject: ")
    mark = int(input("Enter Marks: "))
    students[roll]["marks"][subject] = mark
    print("✅ Marks added successfully!")


def view_student():
    roll = input("Enter Roll Number: ")
    if roll not in students:
        print("❌ Student not found!")
        return
    student = students[roll]
    print(f"\n📌 Student Details for Roll No: {roll}")
    print(f"Name : {student['name']}")
    print(f"Age  : {student['age']}")
    print("Marks:")
    if student['marks']:
        for sub, mark in student['marks'].items():
            print(f"  {sub}: {mark}")
        avg = sum(student['marks'].values()) / len(student['marks'])
        print(f"Average: {avg:.2f}")
    else:
        print("  No marks added yet!")


def delete_student():
    roll = input("Enter Roll Number: ")
    if roll in students:
        del students[roll]
        print("✅ Student deleted successfully!")
    else:
        print("❌ Student not found!")


def view_all():
    if not students:
        print("📭 No students in the system!")
        return
    print("\n📋 All Students:")
    for roll, details in students.items():
        print(f"{roll} - {details['name']} (Age: {details['age']}, Subjects: {len(details['marks'])})")


def menu():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. Add Marks")
        print("3. View Student")
        print("4. View All Students")
        print("5. Delete Student")
        print("6. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            add_marks()
        elif choice == "3":
            view_student()
        elif choice == "4":
            view_all()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice! Try again.")


# Run program
menu()
