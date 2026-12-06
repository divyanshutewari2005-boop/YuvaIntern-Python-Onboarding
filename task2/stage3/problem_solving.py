# Problem Solving Exercises

# Check Prime Number

number = int(input("Enter a number: "))

if number <= 1:
    print("Not a prime number")
else:
    is_prime = True

    for i in range(2, number):
        if number % i == 0:
            is_prime = False
            break

    if is_prime:
        print("Prime number")
    else:
        print("Not a prime number")


# Find factorial

num = int(input("\nEnter a number for factorial: "))

factorial = 1

for i in range(1, num + 1):
    factorial *= i

print("Factorial:", factorial)