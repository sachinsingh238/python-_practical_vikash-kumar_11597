# Name: Vikash Kumar
# Roll Number / ERP: RU-25-11597
# Unit: 2
# Question Number: 2.2


operations = 0  # Global variable used to track function calls/operations.

def fib(n):
    global operations
    operations += 1
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

def factorial(n):
    global operations
    operations += 1
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    global operations
    operations += 1
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    global operations
    operations += 1
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def greet(name="Student", message="Welcome"):
    print(message, name)

def show_details(*, name, course):
    print("Name:", name, "| Course:", course)

def transform(numbers):
    cleaned = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * 0.90, 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    print("After removing negatives:", cleaned)
    print("Even numbers:", evens)
    print("10% discounted values:", discounted)
    print("Squared values:", squared)

while True:
    print("\n1 Fibonacci  2 Factorial  3 Recursive list sum")
    print("4 Binary search  5 Function arguments/scope  6 Data pipeline  0 Exit")
    choice = input("Choice: ")

    if choice == "1":
        n = int(input("Enter n (0-20): "))
        if 0 <= n <= 20:
            print("Fibonacci:", [fib(i) for i in range(n)])
        else:
            print("Enter a value from 0 to 20.")
    elif choice == "2":
        n = int(input("Enter a non-negative number (0-20): "))
        if 0 <= n <= 20:
            print("Factorial:", factorial(n))
        else:
            print("Enter a value from 0 to 20.")
    elif choice == "3":
        nums = list(map(int, input("Enter integers separated by spaces: ").split()))
        print("Recursive sum:", recursive_sum(nums))
    elif choice == "4":
        nums = sorted(map(int, input("Enter sorted integers: ").split()))
        target = int(input("Target: "))
        print("Index:", binary_search(nums, target))
    elif choice == "5":
        greet()
        greet("Vikash", "Hello")
        show_details(name="Vikash Kumar", course="Python Programming")
        print("Global operation counter:", operations)
    elif choice == "6":
        nums = list(map(float, input("Enter numbers separated by spaces: ").split()))
        transform(nums)
    elif choice == "0":
        print("Total recursive operations:", operations)
        break
    else:
        print("Invalid choice. Try again.")
