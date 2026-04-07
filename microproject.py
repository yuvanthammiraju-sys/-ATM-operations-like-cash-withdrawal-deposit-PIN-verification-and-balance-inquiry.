# ATM Simulation Program

# Initial data
balance = 10000

# Let user set their PIN
pin = input("Set your PIN: ")

# PIN Authentication
entered_pin = input("Enter your PIN: ")

if entered_pin != pin:
    print("Incorrect PIN. Access Denied.")
else:
    print("\nWelcome to ATM")

    while True:
        print("\n----- MENU -----")
        print("1. Check Balance")
        print("2. Withdraw Money")
        print("3. Deposit Money")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            print(f"Your balance is: ₹{balance}")

        elif choice == "2":
            amount = float(input("Enter amount to withdraw: "))
            if amount <= balance:
                balance -= amount
                print(f"Withdrawal successful. Remaining balance: ₹{balance}")
            else:
                print("Insufficient balance.")

        elif choice == "3":
            amount = float(input("Enter amount to deposit: "))
            balance += amount
            print(f"Deposit successful. New balance: ₹{balance}")

        elif choice == "4":
            print("Thank you for using ATM. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")