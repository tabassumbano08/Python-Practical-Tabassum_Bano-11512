# Name : Tabassum Bano
# ERP-Id : RU-25-11512
# Unit : 01
# Question : 01



# Que : Menu-Driven Number Theory & Pattern Suite Data Types, Type Casting, Operators, Loops & Jump Statements.


while True:
    print("\n1. Prime Number")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Number Pattern")
    print("5. Future Option")
    print("6. Exit")

    ch = input("Enter choice: ")

    if not ch.isdigit():
        print("Invalid Input")
        continue

    ch = int(ch)

    if ch == 1:
        n = int(input("Enter number: "))
        count = 0

        for i in range(1, n + 1):
            if n % i == 0:
                count += 1

        if count == 2:
            print("Prime Number")
        else:
            print("Not Prime")

        print("Prime Factors:")
        for i in range(2, n + 1):
            if n % i == 0:
                print(i, end=" ")

    elif ch == 2:
        n = int(input("Enter number: "))
        temp = n
        rev = 0
        arm = 0

        while temp > 0:
            r = temp % 10
            rev = rev * 10 + r
            arm = arm + r * r * r
            temp = temp // 10

        if rev == n:
            print("Palindrome")
        else:
            print("Not Palindrome")

        if arm == n:
            print("Armstrong")
        else:
            print("Not Armstrong")

    elif ch == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        x = a
        y = b

        while b != 0:
            r = a % b
            a = b
            b = r

        gcd = a

        if gcd != 0:
            lcm = abs(x * y) // abs(gcd)
        else:
            lcm = 0

        print("GCD:", abs(gcd))
        print("LCM:", lcm)

    elif ch == 4:
        n = int(input("Enter rows: "))

        for i in range(1, n + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif ch == 5:
        pass

    elif ch == 6:
        print("Exit")
        break

    else:
        print("Wrong Choice")
        continue
