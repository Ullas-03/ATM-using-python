print("...! ATM Machine Simulation !...")

pin = "12345"
user_pin = input("Enter PIN: ")

if pin == user_pin:

    balance = 1000

    while True:

        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        option = input("Select option: ")

        match option:

            case '1':
                print("Balance:", balance)

            case '2':
                amount = int(input("Enter deposit amount: "))
                balance += amount
                print("Updated Balance:", balance)

            case '3':
                withdraw = int(input("Enter withdraw amount: "))
                
                if withdraw <= balance:
                    balance -= withdraw
                    print("Withdrawal successful")
                    print("Remaining balance:", balance)
                else:
                    print("Insufficient balance")

            case '4':
                print("Thank you! Exit")
                break

            case _:
                print("Invalid option")

else:
    print("Incorrect PIN! Access Denied ❌")