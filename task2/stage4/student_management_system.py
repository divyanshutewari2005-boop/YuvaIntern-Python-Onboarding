# Student Management System

import json
import os

FILE_NAME = "students.json"


def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not read student data.")
            return {}

    return {}


def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


def add_student(students):
    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    if name in students:
        print("Student already exists.")
        return

    try:
        marks = float(input("Enter marks: "))

        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return

        students[name] = marks
        save_students(students)
        print("Student added successfully.")

    except ValueError:
        print("Invalid marks.")


def view_students(students):
    if not students:
        print("No student records found.")
        return

    for name, marks in students.items():
        print(name, ":", marks)


def search_student(students):
    name = input("Enter student name to search: ").strip()

    if name in students:
        print("Student:", name)
        print("Marks:", students[name])
    else:
        print("Student not found.")


def main():
    students = load_students()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            print("Thank you for using the system.")
            break

        else:
            print("Invalid choice.")


main()