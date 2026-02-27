expenses = []
def add_expense():
    try:
        amount = float(input("Enter amount: "))
        desc = input("Enter description: ")
        expenses.append((amount, desc))
        print("Expense added!")
    except:
        print("Invalid input. Try again. ")

def view_expenses():
    if not expenses:
        print("No expenses yet.")
    else:
        total =  0
        print("\n--- Expenses --- ")
        for i, (amt, desc) in enumerate(expenses):
            print(f"{i+1}. {amt:.2f} - {desc}")
            total += amt
        print(f"\n Total: {total:.2f}")

while True:
    print("\n1. Add Expense\n2. View Expenses\n3. Exit")
    choice = input("Enter choice: ")

    if choice == '1':
        add_expense()
    elif choice == '2':
        view_expenses()
    elif choice == '3':
        print("Good Bye! ")
        break
    else:
        print("Invalid choice.")                        

