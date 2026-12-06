# Debugging and Error Handling

def calculate_average(numbers):

    if len(numbers) == 0:
        return 0

    total = sum(numbers)
    average = total / len(numbers)

    return average


marks = [85, 90, 78, 92]

result = calculate_average(marks)

print("Marks:", marks)
print("Average:", result)