# Name : Tabassum Bano
# ERP-Id : RU-25-11512
# Unit : 02
# Question : 03



# Que : Fault-Tolerant Scientific Calculator & Logger Functions, Standard Library & Exception Handling


import math

operations = 0
history = []

# Custom Exception
class NegativeSqrtError(Exception):
    pass


# Calculator
while True:

    print("\n===== SCIENTIFIC CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sin")
    print("9. Cos")
    print("10. Tan")
    print("11. Show History")
    print("12. Data Pipeline")
    print("13. Exit")

    try:
        ch = int(input("Enter choice: "))

        if ch == 13:
            break

        if ch == 11:
            print("History:", history)
            continue

        if ch == 12:
            arr = list(map(int, input("Enter numbers: ").split()))

            clean = list(filter(lambda x: x >= 0, arr))
            even = list(filter(lambda x: x % 2 == 0, clean))

            square = list(map(lambda x: x * x, even))
            discount = list(map(lambda x: x * 0.90, clean))

            print("Original:", arr)
            print("Without Negative:", clean)
            print("Even Numbers:", even)
            print("Squared:", square)
            print("Discounted:", discount)

            operations += 1
            continue

        if ch < 1 or ch > 10:
            print("Invalid Choice")
            continue

        if ch >= 1 and ch <= 5:

            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if ch == 1:
                result = a + b

            elif ch == 2:
                result = a - b

            elif ch == 3:
                result = a * b

            elif ch == 4:
                result = a / b

            elif ch == 5:
                result = a ** b

        elif ch == 6:

            a = float(input("Enter number: "))

            if a < 0:
                raise NegativeSqrtError("Negative number not allowed")

            result = math.sqrt(a)

        elif ch == 7:

            a = float(input("Enter number: "))
            result = math.log(a)

        elif ch == 8:

            a = float(input("Enter angle: "))
            result = math.sin(math.radians(a))

        elif ch == 9:

            a = float(input("Enter angle: "))
            result = math.cos(math.radians(a))

        elif ch == 10:

            a = float(input("Enter angle: "))
            result = math.tan(math.radians(a))

    except ZeroDivisionError:
        print("Cannot divide by zero")

    except NegativeSqrtError as e:
        print("Error:", e)

    except ValueError:
        print("Please enter a valid number")

    except OverflowError:
        print("Number is too large")

    except Exception as e:
        print("Error:", e)

    else:
        print("Result:", result)

        history.append(result)
        operations += 1

        print("Calculation Successful")

    finally:
        print("Audit Status: Operation Checked")

print("\nTotal Operations:", operations)
print("Final History:", history)
print("Calculator Closed")
