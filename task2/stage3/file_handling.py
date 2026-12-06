# File Handling in Python

# Writing data into a file
with open("student.txt", "w") as file:
    file.write("Name: Divyanshu\n")
    file.write("Course: B.Tech CSE AI & ML\n")
    file.write("Internship: YuvaIntern\n")

print("Data written successfully.")

# Reading data from the file
with open("student.txt", "r") as file:
    content = file.read()

print("\nFile Content:")
print(content)

# Appending new data
with open("student.txt", "a") as file:
    file.write("Status: Learning Python\n")

print("New data added successfully.")
