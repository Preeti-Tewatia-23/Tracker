'''
# WAP that create a tuple storing first 9 terms of fibonacci series:
ist = [0,1]
a = 0
b = 1
c = 0
for i in range(7):
    c = a+b
    a = b
    b = c
    ist.append(c)
tup = tuple(ist)
print("9 Terms of fibonacci series are: ", tup) 


# WAP that receives the index and returns the corresponding value
tup = eval(input("Enter the elements of tuple:" ))
b = int(eval(input("Enter the index value: ")))
c = len(tup)
if b<c :
    print("Value of tuple at index", b, "is:", tup[b])
else:
    print("Index is out of range")    

    

# WAP that receive Fibonacci term & returns a numb telling which term it is.
term = int(input("Enter Fibonacci term: "))
fib = (0,1)
fib_len = 0
while(fib[len(fib)-1]<term):
    fin_len = len(fib)
    fib = fib + (fib[fib_len - 2]+fib[fib_len -1], )
fib_ln = len(fib)
if term == 0 :
    print("0 is Fibonacci term number 1")
elif term == 1:
    print("1 is Fibonacci term number 2")
elif fib[fib_len - 1] == term:
    print(term, "is fibonacci term number", fib_len) 
else:
    print("The term", term, "does not exist in fibonacci series")           



n = eval(input("Enter the numbers: "))
tup = tuple(n)
print("Tuple is: ", tup)
print("Highest value in the tuple is:", max(tup))
print("Lowest value in the tuple is:", min(tup))



# WAP to create a nested tuple to store roll number, name and marks of students
tup = ()
ans = "y"
while ans == "y" or ans == "Y":
    roll_num = int(input("Enter roll number of student: "))
    name = input("Enter the name: ")
    marks = int(input("Enter marks of student: "))
    tup += ((roll_num, name, marks),)
    ans = input("Do you want to enter more marks?(y/n): ")
print(tup)


# WAP that interactively creates a nested tuple to store the marks in three subjects for five students
num_of_students = 2
tup = ()
for i in range(num_of_students):
    print("Enter the marks of student", i+1)
    m1 = int(input("Enter marks in first subject: "))
    m2 = int(input("Enter marks in second subject: "))
    m3 = int(input("Enter marks in third subject: "))
    tup = tup +((m1, m2, m3),)
    print()
print(tup) 
for i in range(num_of_students):
    a = tup[i][0]+ tup[i][1]
    b = a/len(tup[i])
    print(a,b)
    a = b= 0  


#WAP that inputs two tuples and creates a third one
tup1 = eval(input("Enter the elements if first tuple: "))
tup2 = eval(input("Enter the elements of second tuple: "))
tup3 = tup1 + tup2
print(tup3)


# WAP return the length of the shortest string in the tuple of strings str_tuple
str_tuple = ("computer science with python", "Hello Python", "Hello world", "tuple")
shortest_str = min(str_tuple,key=len)
shortest_str_len = len(shortest_str)
print("The length of shortest string in the tuple is: ", shortest_str_len)



# Create a tuple containig the squares of the integers 1 through 50 using a for loop
tup = ()
for i in range(1,51):
    tup = tup + (i**2,)
print("The square of integers from 1 to 50 is: ", tup)    



# Create a tuple ('a', 'bb', 'ccc')
tup = ()
for i in range(1,27):
    tup = tup + (chr(i + 96)* i,)
print(tup)    



# Given a tuple pairs = ((2,5),(4,2),(9,8)), count the number of pairs (a,b)
tup = ((2,5),(4,2),(9,8),(12,10))
count = 0
tup_length = len(tup)
for i in range(tup_length):
    if tup[i][0]%2 == 0 and tup[i][1]%2 == 0:
        count = count + 1
print("The number of pair where both a and b are even: ", count)



# check seq_a == seq_b or not 
seq_a = eval(input("Enter the first tuple: "))
seq_b = eval(input("Enter the second tuple: "))
for i in seq_a:
    if i not in seq_b:
        print("False")
        break
else:
    print("True")    



# WAP that calculates and displays the mean of a tuple with numeric elements
tup = eval(input("Enter the numeric tuple: "))
total = sum(tup)
tup_length = len(tup)
mean = total/tup_length
print("Mean of tuple: ",mean)



tup = eval(input("Enter a tuple: "))
max_count= 0
mode = 0
for i in tup:
    count = tup.count(i)
    if max_count < count:
        max_count = count 
        mode = 1



import statistics
tup = eval(input("Enter a tuple: "))
tup_sum = sum(tup)
tup_len = len(tup)
print("Average of tuple elements is:", tup_sum/tup_len)
print("Mean of tuple element is: ", statistics.mean(tup))



tup1 = ((1,2),(3,4.15,5,15),(7,8,12,15))
total_mean = 0
tup1_len = len(tup1)
for i in range(tup1_len):
    mean = sum(tup1[i])/len(tup1[i])
    print("Mean element", i +1, ":", mean)

total_mean = total_mean + mean
print("Mean of means: ", total_mean/tup1_len) 



tup = eval(input("Enter the tuple: "))
if len(tup) != len(set(tup)):
    print("Duplicator")
else:
    print("Not Duplicator")



tup = eval(input("Enter the tuple: "))
a = min(tup)
print(a)
if a == tup[(len(tup)//2)]:
    print("Yes")
else:
    print("No")    


tup = (1,4,3,2)
half = len(tup)//2
first_half = tup[0:half]
if list(first_half) == sorted(first_half):
    print("First half is sorted")
else:
    print("First half is not sorted")
else:
    b = list(tup)
    b.sort()
    print(b)  



tup = eval(input("Enter the names of the elements: "))
n = input("Enter the name: ")
for i in range(len(tup)):
    if n == tup[i]:
        print("Name exists in the tuple")
        break
else:
    print("Name not exists: ")   



import math
x = int(input("Enter a number: "))
tup = ()
for i in range(2,5):
    tup = (math.pow(x,i))
print(tup)   


t = ("a", "b", "c")
l = ["Hello", "There","are"]
l[0], l[1], l[2] = t
print(l)
'''

