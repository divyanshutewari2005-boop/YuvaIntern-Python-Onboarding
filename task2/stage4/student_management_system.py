
# Student Record Manager

students = {}


def add_student():
    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    try:
        marks = float(input("Enter marks: "))

        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return

        students[name] = marks
        print("Student added successfully.")

    except ValueError:
        print("Please enter valid marks.")


def display_students():
    if not students:
        print("No student records found.")
        return

    print("\nStudent Records:")

    for name, marks in students.items():
        print(name, ":", marks)


while True:
    print("\n===== STUDENT RECORD MANAGER =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        print("Program closed.")
        break

    else:
        print("Invalid choice.")
