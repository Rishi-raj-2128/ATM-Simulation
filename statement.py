import data

def show_statement():
    print("\n📄 Transaction Statement:")
    
    if not data.transactions:
        print("No transactions yet.")
    else:
        for t in data.transactions:
            print("-", t)