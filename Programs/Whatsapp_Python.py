# Grocery List Manager
'''
grocery_list = []
while True:
    print("\nOptions: add/ remove/ show/ exit")
    action = input("What would you like to do?")
    if action == "add":
        item = input("Enter itme to add: ")
        grocery_list.append(item)
        print(f"{item}added.")
    elif action == "remove":
        item = input("Enter item to remove:")
        if item in grocery_list:
            grocery_list.remove(item)
            print(f"{item}removed.")
        else:
            print("Item not found.")    
    elif action == "show":
        print("Your grocery list: ") 
        for i in grocery_list:
            print("-",i)
    elif action == "exit":
        break
    else:
        print("Invalid option")  '''


# Dictionary
student = {
    "name":"Amit",
    "age":21,
    "course":"Python"
}
print(student["age"])
print(student.keys())
print(student.values())
print(student.items())


# Sets
number = {1,2,3,4,5,6,3,2,2,1,4,3,5}
print(number)


# Contact book using Dictionary
'''
contacts = {}
while True:
    print("\n1.Add Conatct\n2.View All\n3.Search\n4.Delete\n5.Exit")
    choice = input("Enter Choice")
    if choice == '1':
        name = input("Name: ")
        phone = input("Phone: ")
        contacts[name]=phone
        print("Conatct Saved!")
    elif choice == '2':
        for name, phone in contacts.items():
            print(f"{name}:{phone}")    
    elif choice == '3':
        name = input("Enter name to search: ")
        if name in contacts:
            print(f"{name}'s phone:{contacts[name]}")
        else:
            print("Contact not found.")
    elif choice == '4':
        name = input("Enter name to delete: ")
        if name in contacts:
            del contacts[name] 
            print("Deleted Successfully.")
        else:
            print("No such contact.")
    elif choice == '5':
        break
    else:
        print("Invalid Choice.")
'''

# Add a new key-value pair
info = {"name":"Alex","age":25}
info["city"] ="New York"
print(info)


# Guess the Number Game
'''
import random
number = random.randint(1,10)
guess = int(input("Guess a number between 1 and 10: "))
if guess == number:
    print("Correct! You guessed it right.")
elif guess < number:
    print("Too low! Try again.")
else:
    print("Too high! Try again.")
print(f"The correct number was:{number}")  
'''

'''
# for Loop
for i in range(5):
    print(i)

# while Loop
count = 1
while count <=5:
    print(count)
    count += 1    


# Multiplication Table Generator
num = int(input("Enter a number: "))
for i in range(1,11):
    print(f"{num} x {i} = {num*i}" )


# Pattern Printer (Staircase of Stars)
rows = 5
for i in range(1,rows +1):
    print("*"*i)


i =  0
while i<3:
    print(i)
    i += 1

i =  0
while i<3:
    i += 1
    print(i)
'''

# Functions in Python
'''
# Defining a function
def greet():
    print("Hello, Python Learner!")
greet() # To call or run the function    

# Function with Parameters
def greet(name):
    print(f"Hello,{name}!")
greet("Sam")

# Return Values
def add(a,b):
    return a+b
result = add (3,5)
print(result) '''

#  Prime Number Checker
'''
def is_Prime(n):
    if n<2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i == 0:
            return False
    return True
# Try it!
num = int(input("Enter a number: "))
if is_Prime (num):
    print("It is a Prime Number: ")
else:
    print("Not a Prime Number: ")    '''


# Function Arguments in Python

# 1. Positional Arguments:
def greet(name, age):
    print(f"{name} is {age} years old.")
greet("Alex", 25)
greet(age=25, name ="Alex")   # 2. Keyword Arguments:

# 3. Default Arguments:
def greet(name, city = "Delhi"):
    print(f"{name} is from {city}")
greet("Preeti") # default city
greet("Priya", "Mumbai") # Overrides Default 

# 4. Variable length Arguments
def total(*numbers):
    return sum(numbers)
print(total(2,4,6))

def display_info(**data):
    for key, value in data.items():
        print(f"{key} = {value}")
display_info(name="john", age = 30) 

# Calculator with Tax
'''
def calculate_total(bill,tip_percent=10,tax_percent =5):
    tip = bill * (tip_percent/100)
    tax = bill * (tax_percent/100)
    return bill + tip + tax 
amount = float(input("Enter bill amount: "))
total_amount = calculate_total(amount,tip_percent=15)
print(f"Total Amount to pay: ${total_amount:.2f}")
'''

def multiply(*args):
    result = 1
    for num in args:
        result *= num
    return result
print(multiply(2,3,4))   

# factorial using recursion
def fact(n):
    if n == 0 or n == 1:
        return 1 
    else:
        return n*fact(n-1)
print(fact(5))  

# fibonacci series using recursion
def fibonacci(n):
    if n == 0:
        return 0 
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1)+ fibonacci(n-2)
for i in range(7):
    print(fibonacci(i), end = "")    


def mystery(n):
    if n == 0:
        return 0 
    else:
        return n + mystery(n-1)
print(mystery(3))  


# Lambda arguments: expression
square = lambda x:x**2
print(square(5))

# map
nums = [1,2,3,4]
squares = list(map(lambda x:x**2, nums))
print(squares)

# filter
nums = [1,2,3,4,5,6]
even = list(filter(lambda x:x%2 == 0, nums))
print(even)

# Filterand Transform List
nums = list(range(1,21))
even_nums = list(filter(lambda x:x%2 == 0, nums))
squared_evens = list(map(lambda x:x**2, even_nums))
print("Even numbers:", even_nums)
print("Squared evens:", squared_evens)

# list comprehension in python
n = [1,2,3,4]
sq = [x**2 for x in n]
print(sq)  # Square all numbers

even = [x for x in n if x%2 == 0]
print(even) # even numbers

names = ["Alice", "Bob"]
upper_names = [names.upper() for names in names]
print(upper_names)

square = []
for x in n:
    square.append(x**2)
print(square)    


# Error Handling in python
'''
try:
    x = int(input("Enter a number: "))
    print(10/x)
except ZeroDivisionError:
    print("You can't divide by zero! ")
except ValueError:
    print("Please Enter a valid number.")        
'''

# Else and finally
'''
try:
    num = int(input("Enter number: "))
except ValueError:
    print("Not a Number! ")
else:
    print("Square is", num**2)
finally:
    print("Done.")  

    

def get_interger(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        print("That's not a valid integer! ")
        return None

num = None
while num is None:
    num = get_interger("Enter an integer: ")

print("Yor entered:", num)    
'''

# module
'''
mymath.py
main.py
utils.py
app.py
'''

# Bank Account
'''
class BnakAccount:
    def __init__(self, owner, balance = 0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount>0:
            self.balance += amount
            print(f"Deposited Rupee{amount}. New balance: Rupee {self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0<amount <= self.balance:
            self.balance -= amount
            print(f"Withdraw Rupee{amount}. New balance: Rupee{self.balance}")
        else:
            print("Insufficient funds or invalid amount.")

    def check_balance(self):
        print(f"{self.owner}, your balance is Rupee{self.balance}")

account1 = BnakAccount("preeu", 11000)                                    
account1.deposit(5000)
account1.check_balance()
'''

