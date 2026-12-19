import math
import data


def deposit():
    try:
        amount = float(input("Enter amount to deposit: ₹"))
    except (ValueError, EOFError):
        print("Please enter a valid numeric amount.")
        return

    if not math.isfinite(amount) or amount <= 0:
        print("Enter an amount greater than zero.")
        return

    data.balance = round(data.balance + amount, 2)
    data.transactions.append(f"Deposited: ₹{amount:.2f}")
    print(f"₹{amount:.2f} deposited successfully!")
