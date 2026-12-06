# Student Marks Management

def calculate_average(marks):
    return sum(marks) / len(marks)


students = {
    "Rahul": [80, 75, 90],
    "Aman": [65, 70, 60],
    "Divyanshu": [90, 85, 95]
}

for name, marks in students.items():

    average = calculate_average(marks)

    print("\nStudent:", name)
    print("Marks:", marks)
    print("Average:", average)

    if average >= 75:
        print("Result: Good Performance")
    else:
        print("Result: Needs Improvement")