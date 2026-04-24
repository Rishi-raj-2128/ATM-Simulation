import data

def deposit():
    amount = float(input("Enter amount to deposit: ₹"))
    
    if amount > 0:
        data.balance += amount
        data.transactions.append(f"Deposited: ₹{amount}")
        print(f"✅ ₹{amount} deposited successfully!")
    else:
        print("❌ Invalid amount!")