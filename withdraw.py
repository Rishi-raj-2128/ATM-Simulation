import math
import data


def withdraw():
    try:
        amount = float(input("Enter amount to withdraw: ₹"))
    except (ValueError, EOFError):
        print("Please enter a valid numeric amount.")
        return

    if not math.isfinite(amount) or amount <= 0:
        print("Enter an amount greater than zero.")
    elif amount > data.balance:
        print("Insufficient balance!")
    else:
        data.balance = round(data.balance - amount, 2)
        data.transactions.append(f"Withdrawn: ₹{amount:.2f}")
        print(f"₹{amount:.2f} withdrawn successfully!")
