# Student Record Manager

students = {}

def add_student():
    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))

    students[name] = marks
    print("Student added successfully.")

def display_students():
    if not students:
        print("No student records found.")
        return

    for name, marks in students.items():
        print(name, ":", marks)

while True:
    print("\n===== STUDENT RECORD MANAGER =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        try:
            add_student()
        except ValueError:
            print("Please enter valid marks.")

    elif choice == "2":
        display_students()

    elif choice == "3":
        print("Program closed.")
        break

    else:
        print("Invalid choice.")