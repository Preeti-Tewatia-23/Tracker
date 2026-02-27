# Prints a greeting for the provided name.
class Greeter:
    def greet(self,name):
        print(f"Hello,{name}!")

g = Greeter()
g.greet("Anurag") 

# Add & Sub two numbers
class calculator:
    def add(self, a, b):
        return a+b

    def sub(self, a, b):
        return a-b

calc = calculator()
print("Sum:", calc.add(5, 3))
print("Subtract:", calc.sub(5, 3))

# Employee with multiple constructor

class Employee:
    def __init__(self, name, id= None, department = None):
        self.name = name
        self.id = id
        self.department = department

    def display_details(self):
        print(f"Name: {self.name}")
        if self.id:
            print(f"ID: {self.id}")

        if self.department:
            print(f"Department: {self.department}")

emp1 = Employee("A")
emp1.display_details()

emp2 = Employee("B", 101)
emp2.display_details()

emp3 = Employee("C", 102, "HR")
emp3.display_details() 


# design a class series calculator

class SeriesCalculator:
    def calculate_sum(self, n, a=1, d=2):
        return n*(2*a+(n-1)*d)//2

sc = SeriesCalculator()
print("Sum of series:", sc.calculate_sum(5)) 


# Max Finder

class MaxFinder:
    def __init__(self, numbers):
        self.numbers = numbers
    def find_max(self):
        if not self.numbers:
            return "List is empty"
        return max (self.numbers)

finder = MaxFinder([1,3,4,2,5])
print("The Largest number is:", finder.find_max())    


# Rectabgle Class with default attributes
class Rectangle:
    def __init__(self, Length = 1, width = 1):
        self.length = Length
        self.width = width

    def set_dimensions(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length*self.width

rect = Rectangle()
print("Default area:", rect.area())
rect.set_dimensions(4,5)
print("Updated area:", rect.area())       
    

# person class with __str__

class Person:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

person = Person("Preeti", "Tewatia")
print(person)


# Student grade calculator
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average (self):
        return sum(self.marks)/ len(self.marks)
    
    def grade(self):
        average = self.average()
        if average >= 90:
            return 'A'
        elif average >= 80:
            return 'B'
        elif average >= 70:
            return 'C'
        elif average >= 60:
            return 'D'
        else:
            return 'F'
        
student = Student("Preeti", [92,88,91])
print(f"{student.name} Grade: {student.grade()}")


# Last digit print
class NumberInWords:
    def last_digit_in_words(self, number):
        last_digit = number%10
        words = ["Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]
        return words[last_digit]
    
niw = NumberInWords()
print(niw.last_digit_in_words(123))


# Object count tracker
class ObjectCounter:
    count = 0

    def __init__(self):
        ObjectCounter.count += 1

    @staticmethod
    def display_count():
        print("Number of ojects created:", ObjectCounter.count) 

a = ObjectCounter()
b = ObjectCounter()
ObjectCounter.display_count()           


# Calculating student results
# Not Done
'''
class StudentResult:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def total(self):
        return sum(self.marks) 

    def average(self):
        print(f" Student: {self.name}")
        print(f" Total Marks: {self.total()}")
        print(f"Average Marks: {self.average()}")

sr = StudentResult("Preeti", [90,88,91])
'''   


# Car Class

class car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display_details(self):
        print(f"Make: {self.make}, Model: {self.model}, Year: {self.year}")

my_car = car("Toyata", "Corolla", 2025)
my_car.display_details()


# Inheritance - Animal Kingdom

class Animal:
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        print("Woof!")

class Cat(Animal):
    def speak(self):
        print("Meow!")

dog = Dog()
cat = Cat()
dog.speak()
cat.speak()   


# Polymorphism with a function:

class Animal():
    def speak(self):
        print("Woof!")

class Cat(Animal):
    def speak(self):
        print("Meow!")

class Parrot(Animal):
    def speak(self):
        print("Squawk!")

def describe_pet(Animal):
    Animal.speak()   

dog = Dog()
cat = Cat()
parrot = Parrot()

describe_pet(dog)
describe_pet(cat)
describe_pet(parrot)


# Encapsulation - 
class Account:
    def __init__(self, balance = 0):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited:{amount}, New balance: {self.__balance}")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient Funds")
        else:
            self.__balance -= amount 
            print(f"Withdrew: {amount}, Remaining Balance: {self.__balance}")

acc = Account(100)
acc.deposit(50)
acc.withdraw(100)
acc.withdraw(100)


# Abstract Classes - 

from abc import ABC, abstractmethod

class Polygon(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Polygon):
    def __init__(self, width, height):
        self.width = width
        self.heigth = height
    def area(self):
        return self.width*self.heigth
class Triangle(Polygon):
    def __init__(self, base, heigth):
        self.base = base
        self.height = heigth
    def area(self):
        return 0.5 * self.base * self.height

rect =Rectangle (10,20)
tri = Triangle(10,10) 
print("Rectangle Area:", rect.area())
print("Triangle Area:", tri.area())           
              

# Multiple Inheritance - 

class Battery:
    def charge(self):
        print("Charging the battery")

class GPS:
    def location(self):
        print("Current location is 123, 456")

class SmartPhone(Battery, GPS):
    pass

phone = SmartPhone()
phone.charge()
phone.location()


# Using Property Decorators - 
class Circle:
    def __init__(self, radius):
        self.__radius = radius

    @property
    def radius(self):
        return self.__radius

    @radius.setter
    def radius(self, value):
        if value >= 0:
            self.__radius = value
        else:
            print("Radius cannot be negative")

    def area(self):
        return 3.14159 * self.__radius ** 2

circle = Circle(5)
print("Area:", circle.area())
circle.radius = -10
print("Radius: ", circle.radius)


# Dynamic Attribute Addition Demonstrate -
class Vehicle:
    pass

car = Vehicle()
car.make = "Toyota"
car.model = "Camry"
print(f"Car: {car.make} {car.model}")


# Interface Implementation - 

from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass
class Rectangle(Shape):
    def __init__(self, width, height, area):
        self.width = width
        self.height = height
        
    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width +self.height)

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius **2

    def perimeter (self):
        return 2*3.14159 * self.radius 

rectangle = Rectangle(10,20)
circle = Circle(5)
print("Rectangle Area:", rectangle.area())
print("Rectangle Perimeter:", rectangle.perimeter())
print("Circle Area:", circle.area())
print("Circle Perimeter:", circle.perimeter())


# Composition Over Inheritance -
class Author:
    def __init__(self, name):
        self.name = name

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def display(self):
        print(f"Book: {self.title}, Author: {self.author}")

book = Book("Python Programming", "John Doe") 
book.display()          


# Operator overloading - Create a Vector Class
class Vector:
    def __init__(self,x,y):
        self.x = x
        self.y = y

    def __add__(self,other):
        return Vector(self.x + other.x, self.y + other.y) 

    def __str__(self):
        return f"({self.x}, {self.y})"
   
v1 = Vector(2,4)
v2 = Vector(1,-1)
print("Vector Addition:", v1 + v2)   


# Static & Class Method Demonstrate
class Calculator:
    @staticmethod
    def add(a,b):
        return a+b
    
    @classmethod
    def multiply(cls, a, b):
        return a*b
    
print("Addition:", Calculator.add(5,3))
print("Multiplication:", Calculator.multiply(4,5)) 


# Managing Private Attributes -
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @property
    def name(self):
        return self.__name

    @name.setter
    def name (self, value):
        if isinstance(value, str) and len(value) >0:
            self.__name = value
        else:
            print("Invalid Name")

    @property
    def age(self):
        return self.__age
    
    @age.setter
    def age(self, value):
        if isinstance(value, int) and value >= 0:
            self.__age = value
        else:
            print("Invalid age") 

person = Person("John Doe", 30)
print("Name:", person.name)
print("Age:", person.age)
person.name =""
person.age = -5    


# # Public Access Modifier

class Animal:
    def __init__(self, name, home):
        self.name = name # Public attribute
        self.home = home  # Public attribute

# Public Method
def display_data(self):
    print(self.name, "Lives in", self.home)

# Instantiating the class -
wild_animal = Animal("Lion", "Den")

# Printing the values of the public attributes
print(wild_animal.name)
print(wild_animal.home)

# calling the method to print details
wild_animal.display_data()
                        

# Protected Access Modifier -

class Animal:
    def _init__(self, name, home):
        self._name = name # Protected attribute
        self._home = home # Proctedted attribute

# Protected Method
def _display_dat(self):
    print(self._name, "lives in", self._home)

# Instantiating the class
wild_animal = Animal("Lion", "Den")

# Printing the values of the protected attributes
# Note: Accessing protected members is possible, but it's discouraged
print(wild_animal._name)
print(wild_animal._home)

# Calling the protected method
wild_animal._display_data()


# Private Access Modifier - 
class Animal:
    def __init__(self, name, home):
        self._name = name # Private attribute
        self._home = home # Private attribute

# Private method
def __display_data(self):
    print(self.__name, "lives in ", self._home)

# Instantiating the class
wild_animal = Animal("Lion", "Den")


# Accessing Private Members using Name Mangling
class Animal:
    def __init__(self, name, home):
        self._name = name # Private Attribute
        self._home = home # Private Attribute

# Private Method
def _display_data(self):
    print(self._name, "lives in", self._home)

# Instantiating the class
wild_animal = Animal("Lion", "Den")

# Accessing Private Attribute using Name Mangling
print(wild_animal._Animal_name)
print(wild_animal._Animal_home)

wild_animal._Animal_display_data()

