
"""
Name: RJ Joshua C. Zaratan
Section: IV-BSIT B
Activity: ELEC 4 - P6
Date: December 5, 2026
"""

# Base case: if n is 0, return 1.
# Recursive call: multiply n by factorial of n - 1.
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


# Base case: if n is 0 or 1, return n.
# Recursive call: add the previous two Fibonacci numbers.
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: if n is 0, return 0.
# Recursive call: add n to the sum of numbers before it.
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case: if the list is empty, return False.
# Recursive call: search the remaining items.
def search(items, target):
    if len(items) == 0:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


def main():
    while True:
        print("\n===== RECURSION TOOLKIT =====")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of Numbers")
        print("4. Search in List")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            n = int(input("Enter a number: "))
            if n < 0:
                print("Please enter a non-negative number.")
            else:
                print("Factorial:", factorial(n))

        elif choice == "2":
            n = int(input("Enter number of terms: "))
            if n < 0:
                print("Please enter a non-negative number.")
            else:
                print("Fibonacci:", end=" ")
                for i in range(n):
                    print(fibonacci(i), end=" ")
                print()

        elif choice == "3":
            n = int(input("Enter a number: "))
            if n < 0:
                print("Please enter a non-negative number.")
            else:
                print("Sum:", sum_numbers(n))

        elif choice == "4":
            items = [10, 20, 30, 40, 50]
            print("List:", items)
            target = int(input("Enter number to search: "))

            if search(items, target):
                print("Number found!")
            else:
                print("Number not found.")

        elif choice == "5":
            print("Exiting Recursion Toolkit...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
