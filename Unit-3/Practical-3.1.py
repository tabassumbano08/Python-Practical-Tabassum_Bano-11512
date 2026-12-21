# Name : Tabassum Bano
# ERP-Id : RU-25-11512
# Unit : 03
# Question : 01



# Que : Multi-Account Banking Application Classes, Constructors, Encapsulation & Class Variables


class BankAccount:

    total_accounts = 0
    interest_rate = 5

    def __init__(self, name, acc_no, balance):
        self.name = name
        self._acc_no = acc_no
        self.__balance = balance
        self.history = []

        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposit " + str(amount))
            print("Money Deposited")
        else:
            print("Invalid Amount")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdraw " + str(amount))
            print("Money Withdrawn")
        else:
            print("Insufficient Balance")

    def transfer(self, other, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount

            self.history.append("Transfer " + str(amount))
            other.history.append("Received " + str(amount))

            print("Transfer Successful")
        else:
            print("Transfer Failed")

    def show_balance(self):
        print("Name:", self.name)
        print("Account:", self._acc_no)
        print("Balance:", self.__balance)

    @classmethod
    def update_interest(cls, rate):
        cls.interest_rate = rate
        print("Interest Updated")

    @staticmethod
    def validate(acc_no):
        return len(acc_no) == 10 and acc_no.isdigit()


accounts = []

while True:

    print("\n===== BANK MENU =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Transfer")
    print("6. Total Accounts")
    print("7. Update Interest")
    print("8. Transaction History")
    print("9. Exit")

    try:
        ch = int(input("Enter choice: "))

        if ch == 1:
            name = input("Enter name: ")
            acc = input("Enter account number: ")

            if BankAccount.validate(acc):
                balance = float(input("Enter opening balance: "))

                if balance >= 0:
                    obj = BankAccount(name, acc, balance)
                    accounts.append(obj)
                    print("Account Created")
                else:
                    print("Invalid Balance")
            else:
                print("Invalid Account Number")

        elif ch == 2:
            acc = input("Enter account number: ")

            for obj in accounts:
                if obj._acc_no == acc:
                    amount = float(input("Enter amount: "))
                    obj.deposit(amount)
                    break
            else:
                print("Account Not Found")

        elif ch == 3:
            acc = input("Enter account number: ")

            for obj in accounts:
                if obj._acc_no == acc:
                    amount = float(input("Enter amount: "))
                    obj.withdraw(amount)
                    break
            else:
                print("Account Not Found")

        elif ch == 4:
            acc = input("Enter account number: ")

            for obj in accounts:
                if obj._acc_no == acc:
                    obj.show_balance()
                    break
            else:
                print("Account Not Found")

        elif ch == 5:
            a1 = input("Sender account: ")
            a2 = input("Receiver account: ")

            sender = None
            receiver = None

            for obj in accounts:
                if obj._acc_no == a1:
                    sender = obj
                if obj._acc_no == a2:
                    receiver = obj

            if sender != None and receiver != None:
                if sender != receiver:
                    amount = float(input("Enter amount: "))
                    sender.transfer(receiver, amount)
                else:
                    print("Same account not allowed")
            else:
                print("Account Not Found")

        elif ch == 6:
            print("Total Accounts:", BankAccount.total_accounts)

        elif ch == 7:
            rate = float(input("Enter interest rate: "))
            BankAccount.update_interest(rate)

        elif ch == 8:
            acc = input("Enter account number: ")

            for obj in accounts:
                if obj._acc_no == acc:
                    print(obj.history)
                    break
            else:
                print("Account Not Found")

        elif ch == 9:
            print("Thank You")
            break

        else:
            print("Invalid Choice")

    except ValueError:
        print("Please enter valid input")
