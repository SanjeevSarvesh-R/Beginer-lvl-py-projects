def show_balance(balance):
    print(f"\n Your current balance is: ₹{balance:.2f}\n")
    return balance


def deposit(balance):
    try:
        amount = float(input("Enter the amount to deposit: ₹"))
        if amount > 0:
            balance += amount
            print(f" ₹{amount:.2f} deposited successfully!")
        else:
            print(" Deposit amount must be positive.")
    except ValueError:
        print("Invalid input. Please enter a number.")
    return balance


def withdraw(balance):
    try:
        amount = float(input("Enter the amount to withdraw: ₹"))
        if amount > balance:
            print(" Insufficient funds!")
        elif amount <= 0:
            print(" Withdrawal amount must be positive.")
        else:
            balance -= amount
            print(f" ₹{amount:.2f} withdrawn successfully!")
    except ValueError:
        print(" Invalid input. Please enter a number.")
    return balance


def main():
    balance = 0
    is_running = True

    while is_running:
        print("\n === BANKING PROGRAM ===")
        print("1️⃣  Show Balance")
        print("2️⃣  Make a Deposit")
        print("3️⃣  Withdraw Money")
        print("4️⃣  Exit")

        choice = input("\nEnter your choice (1-4): ")

        if choice == "1":
            balance = show_balance(balance)
        elif choice == "2":
            balance = deposit(balance)
        elif choice == "3":
            balance = withdraw(balance)
        elif choice == "4":
            print("\n Thank you for using our bank! Have a great day!")
            is_running = False
        else:
            print(" Invalid choice! Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()
