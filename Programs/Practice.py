'''
n = 5    # factorial
a = 1
for i in range(1, n+1):
    a = a*i
print(a)


a = 2     # sum of fraction positive and negative numbers
b = 9
sum_1 = 0 
for i in range(5):
    sum_1 = sum_1 + a/b 
    a = a+6
    b = b+8
a = 5 
b = 13
sum_2 = 0
for i in range(4):
    sum_2 = sum_2 + a/b
    a = a+6
    b = b+8
sum_3 = sum_1 - sum_2
print(sum_3)   


n = 5       # 1^2 + 3^2 + 5^2
sum_1 = 0
for i in range(1, n+1, +2):
    sum_1 = i**2 + sum_1
print(sum_1)    
'''


'''n = int(input("Enter number of employees: "))
count_1 = 0
count_2 = 0
count_3 = 0
for i in range(1, n+1):
    age = int(input("Enter age: "))
    if age > 20 and age < 25:
        count_1 = count_1 + 1
    elif age > 25 and age < 30:
        count_2 = count_2 + 1
    elif age > 30 and age < 35:
        count_3 = count_3 + 1
print(count_1 ,"employees falls in age category between 20 - 25")                
print(count_2 ,"employees falls in age category between 25 - 30")                
print(count_3 ,"employees falls in age category between 30 - 35")   '''



'''
n = int(input("Enter the value of n: "))
x = int(input("Enter the value of x: "))
sum_1 = 0 
for i in range(1, n+1):
    sum_1 = sum_1 + (x**i)/i
print(sum_1)    



numbers = [5,2,9,1,7]
ascending = sorted(numbers)
print("Ascending Order: ", ascending)
descending = sorted(numbers, reverse =True)
print("Descending Order: ", descending)



a = int(input("Enter value of a: "))
b = int(input("Enter value of b: "))
c = int(input("Enter value of c: "))
d = int(input("Enter value of d: "))
if a>b:
    a,b=b,a
if b>c:
    b,c=c,b
if c>d:
    c,d=d,c

print("Ascending Order: ", a, b, c, d)
print("Descending Order: ", d, c, b,a)  



a = int(input("Enter value of a: "))
b = int(input("Enter value of b: "))
c = int(input("Enter value of c: "))
if a<=b and a<=c:
    if b<=c:
        print("Ascending Order: ", a, b, c)
        print("Descending Order: ", c, b, a)
    else:
        print("Ascending Order: ", a, c, b)
        print("Descending Order: ", b, c,a)

elif b<=a and b<=c:
    if a<=c:
        print("Ascending Order: ",b ,a, c)
        print("Descending Order: ",c ,a , b)
    else:
        print("Ascending Order: ",b ,c ,a)
        print("Descending Order: ",a ,c ,b)

else:
    if a<=b:     
        print("Ascending Order: ",c ,a ,b)
        print("Descending Order: ",b ,a, c)
    else:
        print("Ascending Order: ",c ,b ,a)
        print("escending Order: ",a ,b ,c)  



n1 = int(input("Enter value of n1: "))
n2 = int(input("Enter value of n2: "))
min = 0 
if n1>n2:
    min = n2
else:
    min = n1
for i in range(1,min+1):
    if n1%i == 0 and n2%i == 0:
        hcf = i
lcm = (n1*n2)/hcf
print(hcf)
print(lcm)               


n = int(input("enter the value of n: "))
s = 0
for i in range(1,n+1):
    sum = 1
    for j in range(1,i+1):
        sum = sum+j
s = sum+i 
print("Series is: ",s)   



n = int(input("enter the value of n: "))
sum = 0
for i in range(1,n):
    if n%i == 0:
        sum += i
if sum == n:
    print(n,"is a perfect number")
else:
    print(n,"is not a perfect number")            


n = 5
k = round(n/2)*2
for i in range(0,n,2):
    for j in range(0,k+1):
        print(end=" ")
    for j in range(0,i+1):
        print("*",end=" ")
    k = k-2
    print()
k = 1
for i in range(n-1,0,-2):
    for j in range(0,k+2):
        print(end=" ")
    for j in range(0,i-1):
        print("*",end=" ")
    k = k+2
    print()  



n = int(input("Enter any number: "))
rem = 0
arm = 0
while n>0:
    rem = n%10
    arm = arm +rem**3
    n = n//10
if (n==arm):
    print(n,"It is an armstrong number")    
else:
    print(n,"It is not an armstrong number") 



l1 = eval(input("Enter your list: "))
n = int(input("Enter the number you want to search: "))
for i in range(0,len(l1)):
    if l1[i]==n:
        print("Number is searched at",i+1,"position")
        break
else:
    print("Number is not found in given list")  



l1 = [1,2,3]
l2 = [1,2,3]
l3 = []
for i in range(0,len(l1)):
    l3.append(l1[i]+l2[i])
print(l3) 


n = [1,2,3,4]
for i in range(0,len(n)):
    l1 = n[-1: ]+n[0:-1]
    l2 = l1[-1: ]+l1[0:-1]
    l3 = l2[-1: ]+l2[0:-1]
print(l1)
print(l2)
print(l3)  


l = []
ch = 97
for i in range(1,27):
    l.append(chr(ch)*i)
    ch = ch+1
print(l) 



l = []
for i in range(0,50):
    l.append(i)   
print(i)  



l = [0,1]
a = 0
b = 1
for i in range(0,5):
    c = a+b
    a = b
    b = c
    l.append(c)
print(l)
n = int(input("Enter a number you want to seacrh: "))
print(l[n])
   


l = [1,2,3]
n = int(input("Enter a number you want to add: "))
for i in range(0,len(l)):
    l[i] = l[i] + n
print(l)  



l = [1,3,5,8,9,6,8,5,8]
l1 = []
start = int(input("Enter your starting index: "))
end = int(input("Enter your ending index: "))
l1 = l[start:end]
print(max(l1))



l = [11,23,11,23,35,45]
l1 = []
l2 = []
for i in range(0,len(l)):
    if l[i] not in l1:
        l1.append(l[i])
    else:
        l2.append(l[i])
l1.extend(l2)
print(l1)  



l1 = [11,12,13]
l2 = [11,12,15]
for i in range(0,len(l1)):
    if l1[i] != l2[i]:
        print("The different index is", i)
        break



l = [1,1,1,1,1,1,1,1,2]
n = int(input("Enter a number you want to count: "))
print(l.count(n))
'''
'''
l = [1,-2,3,-4,5,-6,7,-8,9,-10]
l1 = []
l2 = []
for i in range(0,len(l)):
    if l[i]>0:
        l1.append(l[i])
    else:
        l2.append(l[i])
print(l1)
print(l2)       

l = [1,2,3,4,5]
neg = -1
for i in range(0, len(l)//2):
    l[neg], l[i] = l[i], l[neg]
    neg = neg-1
print(l)  

l = []
n = int(input("Enter the number of student"))
for i in range(1, n+1):
    email = input("Enter email id of students + str[i]" )
    l.append(email)
    etuple = tuple(l)
l1 = []
l2 = []
for i in range(n):
    email = etuple[i].split('@')  
    l1.append(email[0])  
    l2.append(email[1]) 
unametup = tuple(l1)
dnametup = tuple(l2)
print("Username")
print(unametup)
print("domain name")
print(dnametup)      '''


l = [153,25,798]
l1 = []
l2 = []
for i in range(0,len(l)):
    arm = 0
    n = l[i]
    while l[i]>0:
        rem = l[i]%10
        arm = arm + rem**3
        l[i] = l[i]//10
    if (n == arm):
        l1.append(n)
    else:
        l2.append(n)
print(l1)
print(l2)  
print(max(l1))
print(max(l2))


l = [1,2,3,4,5]
sum = 0
for i in range(0,len(l)):
    if l[i]%2 != 0:
        sum = sum + l[i]
print(sum)        


l1 = [1,2]
l2 = [1,3]
for i in range(0,len(l1)):
    if l1[i] != l2[i]:
        print("Overlapped")
else:
    print("Separated")  


l = [12,4,5,7]
a = l.sort()
print(l)
print(l[-2])


