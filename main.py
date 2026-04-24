from deposit import deposit
from withdraw import withdraw
from balance import display_balance
from statement import show_statement

while True:
    print("\n====== ATM MENU ======")
    print("1. Display Balance..")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Statement")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_balance()

    elif choice == "2":
        deposit()

    elif choice == "3":
        withdraw()

    elif choice == "4":
        show_statement()

    elif choice == "5":
        print("👋 Thank you for using ATM!")
        break

    else:
        print("❌ Invalid choice! Try again.")