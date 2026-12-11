# Lists in Python

fruits = ["Apple", "Banana", "Mango"]

print("Original List:", fruits)

fruits.append("Orange")
print("After Append:", fruits)

fruits.insert(1, "Grapes")
print("After Insert:", fruits)

fruits.remove("Banana")
print("After Remove:", fruits)

print("First Fruit:", fruits[0])
print("Total Fruits:", len(fruits))

fruits.sort()
print("Sorted List:", fruits)
