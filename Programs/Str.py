'''str = "Hello World with Python"
a = str.lower()
print(a)
b = str.upper()
print(b)
c = str.capitalize()
print(c)
d = str.isalnum()
print(d)
e = str.isalpha()
print(e)
f = str.isascii()
print(f)
g = str.isdigit()
print(g)
h = str.isdecimal()
print(h)
i = str.islower()
print(i)
j = str.isspace()
print(j)
k = str.istitle()
print(k)
l = str.isnumeric()
print(l)
m = str.isupper()
print(m)
n = str.lstrip()
print(n)
o = str. 

uname = input("Enter user name")
code = input("Enter code")
if uname in code:
    print("Your Code should contain your user name.")
print("Thank You")    

uname = input("Enter user name:")
pcode = input("Enter code:")
if uname not in pcode and pcode == 'Trident111':
    print("Your code is valid")
else:
    print("Your code is not valid")    

s1 = input("Enter string1: ")
s2 = input("Enter string2: ")
print("Original strings:", s1,s2)
if s1 in s2:
    s3 = s2[0:4]+"Restore"
print("Final strings:", s1,s3)     

s = input("Enter a string: ")
if (s==s[::-1]):
    print(s," is a Palindrome.")
else:
    print(s," is not a Palindrome.")   


line = input("Enter line: ")
sub = input("Enter substring: ")
length = len(line)
lensub = len(sub)
start = count = 0 
end = length
while True:
    pos = line.find(sub,start,end)
    if pos != -1:
        count += 1
        start = pos + lensub
    else:
        break
    if start >= length:
        break
print("No. of Occurrences of", sub, ':', count)             


print("Enter words of your school motto, one by one")
w1 = input("Enter word 1: ")
w2 = input("Enter word 2: ")
w3 = input("Enter word 3: ")
w4 = input("Enter word 4: ")
motto = " ".join([w1, w2, w3, w4])
print("Enter your school's foundation date.")
dd = input("Enter dd: ")
mm = input("Enter mm: ")
yyyy = input("Enter yyyy: ")
dt = "/".join([dd,mm,yyyy])
print("school motto: ", motto)
print("school foundation date: ",dt)                   


a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))
c = int(input("Enter the value of c: "))

if a>b:
    if b>c:
        print(a ,b ,c)
    else:
        if a<c:
            print(a ,c ,b) 
        else:
            print(c , a ,b)
else:
    if c<b:
        print(c ,a ,b)
    else:
        if c<a:
            print(b ,c ,a)
        else:
            print(b ,a ,c)                



import math
a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))
c = int(input("Enter the value of c: "))
root_1 = 0 
root_2 = 0
det = b*b-4*a*c
if det == 0:
    root_1 = (-b)/2*a
    print(root_1, "Both are same")
elif det >0:
    root_1 = ((-b)+math.sqrt((b*b-4*a*c)))/2*a
    print(root_1)
    root_2 = ((-b)-math.sqrt((b*b-4*a*c)))/2*a
    print("root is" , root_2)
else:
    print("Enter correct number")                 



n = int(input("Enter a number: "))
for i in range(1,11):
    print(n,"*",i,"=",n*i)
    i = i+1                                 


n = 7
sum = 0
for i in range(1, n+1):
    sum = sum+i 
print(sum)                         


import random
sno = random.randint(10,50)
guess_no = int(input("Guess the number"))
for i in range(1,5):
    if sno == guess_no:
        print("You have guesses right")
        break
    guess_no = int(input("Guess the number"))
    if i == 4:
        print("Sorry you have loose the game")             


n = 10
sum_1 = 0
sum_2 = 0
for i in range(1,11):
    if i%2 == 0:
        sum_1 = sum_1 + 1
    else:
        sum_2 = sum_2 + 1
print(sum_1)
print(sum_2)            


n = input("Enter your number ")
power = len(n)
a = int(n[0])
print(a**power)
b = int(n[-1])
print(b**power)             


n = int(input("Enter a number "))
a = 1
for i in range(1, n+1):
    a = a*i
print(a)                                                        



n = int(input("Enter a 6 digit number: "))
n_1 = n%100
print(n_1, end =" ")
a = n//100
n_2 = a%100
print(n_2, end =" ")
b = a//100
print(b, end=" ")              


n = int(input("Enter any number: "))
count = 0
for i in range(2,n):
    if n%i == 0:
        print("This is not a Prime number")
        break
else:
    print("This is a Prime number")              


a = input("Enter any number")
b = len(a)
n = int(a)
rev = 0
for i in range(0,n):
    if n>b:
        digit = n%10
        rev = rev*10 + digit 
        n = n//10
        print(rev)
else:
    print("Enter a number more than 4 digit")    


n = int(input("Enter a number: "))
if n%10 == 4:
    print("Ends with 4")
elif n%10 == 8:
    print("Ends with 8")
else:
    print("Neither")        


n = int(input("Enter a number: "))
for i in range(11,n):
    print(i)
    if i//3 == 0:
        print("Tipsy")
    elif i//7 == 0:
        print("Topsy")
else:
    print("Tipsy Topsy")            


x = input("Enter a number: ")
n = len(x)
print("Length of a number x: ")
a = int(x)
b = a//(10**(n-1))
y = (n*10)+b
print(y)                  


n = int(input("Enter the number :"))
m = int(input("Enter the number :"))
for i in range(1,n):
    if n%m == 0:
        print(n, "is divisible by", m)
        if i%2 == 0:
            print(i,"is even")
        else:
            print(i,"is odd") 
    else:
        print(n, "is not divisible by m")                



str_1 = input("Enter first string: ")
str_2 = input("Enter second string: ")
small = str_1
large = str_2
if len(str_1)>len(str_2):
    large = str_1
    small = str_2
print(small)
len_large = len(large)
for i in range(len_large // 2):
    print(' '*i,large[i],' '*(len_large-2*i),large[len_large-i-1], sep = '')    



n = int(input("Enter the number: "))
num = (1000,900,500,400,100,90,50,40,10,9,5,4,1)
rom = ('M', 'CM', 'D', 'CD','C','XC','L','XL','X','IX','V','IV','I')
result = ''
for i in range(len(num)):
    count = int(n/num[i])
    result += str(rom[i]*count)
    n -= num[i]*count
print(result)   



str = input("Enter a string: ")
count = 0
for ch in str:
    if ch.isspace():
        count += 1
print("No of words =", (count + 1)) 



str = input("Enter a formula: ")
count = 0 
for ch in str:
    if ch == '(':
        count += 1
    elif ch == ')':
        count -= 1

if count == 0:
    print("Formula has same number of opening and closing parentheses")
else:
    print("Formula has unequal number of opening and closing parentheses")                



str = input("Enter a string: ")
count = 0 
for ch in str:
    lch = ch.lower()
    if lch == 'a'\
        or lch == 'e'\
        or lch == 'i'\
        or lch == 'o'\
        or lch == 'u':
        count += 1
print("Vowel Count =", count)        




str = input("Enter a string: ")
words = str.split()
longword = ''
for w in words:
    if len(w)> len(longword):
        longword = w 
print("Longest Word =", longword)        
       '''


str = input("Enter a string: ")
words = str.split()
newstr = " "
for w in words:
    rw = " "
    for ch in w:
        rw = ch + rw
    newstr += rw + " "
print(newstr)        
    