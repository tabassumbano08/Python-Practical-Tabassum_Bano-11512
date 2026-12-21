# Name : Tabassum Bano
# ERP-Id : RU-25-11512
# Unit : 02
# Question : 02



# Que : Functional Data Pipeline & Recursive Toolkit Functions, Scope, Lambda, Map/Filter & Recursion


operations = 0

# Fibonacci Function
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)


# Factorial Function
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)


# Recursive List Sum
def list_sum(arr):
    if len(arr) == 0:
        return 0
    return arr[0] + list_sum(arr[1:])


# Binary Search
def binary_search(arr, low, high, key):

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid

    elif key < arr[mid]:
        return binary_search(arr, low, mid-1, key)

    else:
        return binary_search(arr, mid+1, high, key)


# Default Argument
def greet(name="Student"):
    print("Hello", name)


# Keyword Argument
def student(name, age):
    print("Name:", name)
    print("Age:", age)


# Local and Global Scope
def calculate():
    global operations
    operations += 1
    x = 10
    print("Local Variable:", x)


while True:

    print("\n===== MENU =====")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. List Sum")
    print("4. Binary Search")
    print("5. Map and Filter")
    print("6. Default and Keyword")
    print("7. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:

        n = int(input("Enter number: "))

        for i in range(n):
            print(fibonacci(i), end=" ")

        calculate()

    elif ch == 2:

        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))
        calculate()

    elif ch == 3:

        arr = list(map(int, input("Enter numbers: ").split()))

        print("Sum:", list_sum(arr))
        calculate()

    elif ch == 4:

        arr = list(map(int, input("Enter sorted numbers: ").split()))
        key = int(input("Enter search value: "))

        print("Position:", binary_search(arr, 0, len(arr)-1, key))
        calculate()

    elif ch == 5:

        arr = list(map(int, input("Enter numbers: ").split()))

        clean = list(filter(lambda x: x >= 0, arr))

        even = list(filter(lambda x: x % 2 == 0, clean))

        square = list(map(lambda x: x*x, even))

        discount = list(map(lambda x: x*0.90, clean))

        print("Original:", arr)
        print("Clean:", clean)
        print("Even:", even)
        print("Squared:", square)
        print("Discounted:", discount)

        calculate()

    elif ch == 6:

        greet()
        greet("Anirudh")

        student(age=20, name="Anirudh")

        calculate()

    elif ch == 7:

        print("Total Operations:", operations)
        break

    else:
        print("Invalid Choice")
