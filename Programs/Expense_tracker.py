# Expense Tracker Proejct

expensesList = [] # List of all expense in form of dictionary
print("Welcome to Expense Tracker : Kharcha kam kiya kro")

while True:
    print("===MENU===")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View total Kharcha")
    print("4. Exit")

    choice = int(input("Please Enter Your Choice : "))

# Add Expense
    if(choice == 1):
        date = input("Kis date pr kharcha kra tha ? ")
        category = input("Kis type ka karcha tha ? (Food, Travel, Makeup, other)")
        description = input("All details Please!")
        amount = float(input("Kitne ka kharcha tha ? Amount ??"))

        expense = {
            "date" : date,
            "category" : category,
            "description" : description,
            "amount" : amount
        }

        expensesList.append(expense)
        print("\n Done Bro Expense is added Successfully")


# 2. View all expenses
    elif(choice == 2):
        if (len(expensesList) == 0):
            print("No expense, Jaao phle kharcha kro. ")
        else:
            print("==== Ye rha apka sara expense ==== ")
            count = 1
            for eachkharcha in expensesList:
                print(f"Expense No. 1 {count}-> {eachkharcha ["date"]}, {eachkharcha ["category"]}, {eachkharcha ["description"]}, {eachkharcha ["amount"]}")
                count = count + 1

# 3. View Total Spending
    elif(choice == 3):
        total = 0
        for eachkharcha in expensesList:
            total = total + eachkharcha["amount"]

        print("\n Total Expense = ", total)   

#4. Exit
    elif(choice == 4):
        print("Thankyou For using")
        break

    else:
        print("Invalid Choice. Try Again")
        

