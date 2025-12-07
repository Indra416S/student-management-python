students = []

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    course = input("Enter course: ")
    students.append({
        "name": name,
        "roll": roll,
        "course": course
    })
    print("✅ Student added successfully!\n")

def view_students():
    if not students:
        print("⚠️ No students found.\n")
        return
    print("\n📘 Student List:")
    for i, s in enumerate(students, start=1):
        print(f"{i}. Name: {s['name']} | Roll: {s['roll']} | Course: {s['course']}")
    print()

def delete_student():
    view_students()
    if not students:
        return
    try:
        index = int(input("Enter student number to delete: "))
        if 1 <= index <= len(students):
            removed = students.pop(index - 1)
            print(f"❌ Removed student: {removed['name']}\n")
        else:
            print("⚠️ Invalid number.\n")
    except ValueError:
        print("⚠️ Please enter a valid number.\n")

while True:
    print("====== Student Management System ======")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        delete_student()
    elif choice == "4":
        print("✅ Exiting program...")
        break
    else:
        print("⚠️ Invalid choice. Try again.\n")
