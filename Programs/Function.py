'''
def print_pattern(num):
    for i in range(1,num+1):
        print("*"*i)

num = int(input("Enter a number: "))
print("Pattern for input", num, ":")
print_pattern(num)      



def calculate_area(length, width):
    area = length * width
    return area

length = int(input("Enter the length: "))
width = int(input("Enter the width: "))

result = calculate_area(length, width)
print("Area of the rectangle:", result)



import math
num  = 16
square_root = math.sqrt(num)
print("Square root of", num, ":", square_root)



def power(b,p):
    y = b**p
    return y 

def calc_square(x):
    a = power(x,2)
    return a

n = 5
result = calc_square(n)
print(result)



num = 1
def my_fun():
    return num
print(num)
print(my_fun())
print(num)



num = 1
def my_fun():
    num = 10
    return num

print(num)
print(my_fun())
print(num)



num = 1
def my_fun():
    global num
    num = 10

print(num)
print(my_fun())
print(num)   



def display():
    print("Hello",)
display()
print("Bye!")    



a= 10
y = 5
def myfun(a):
    y = a
    a = 2
    print("y=",y,"a=",a)
    print("a+y",a+y)
    return a+y
print("y=",y,"a=",a)
print(myfun(a))
print("y=",y,"a=",a)
print("y=",y,"a=",a)
'''


