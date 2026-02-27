'''
cost_price = int(input("Enter the cost price: "))
sale_price = int(input("Enter the sale price: "))

if sale_price > cost_price:
    profit = sale_price-cost_price
    print("You're in profit", profit)
elif cost_price >sale_price:
    loss = cost_price-sale_price
    print("you're in loss", loss)
else:
    print("Wrong Answer")   '''

'''
str = input("Enter you text: ")
count = 0
conconent = 0
for x in str:
    if x== 'a'or x == 'e'or x == 'i' or x == 'o' or x == 'u':
        count = count+1
    else:
        conconent = conconent+1
print("consonent are: ", conconent)
print("number of vowels are: ", count)  


str = input("Enter your text: ")
length = len(str)
print(length)
print("Your answer is: ")
for a in range(-1, -length-1, -1):
    print(str[a])           


n = int(input("Enter value of n : "))
for i in range(1,n+1,2):
    print(i, end=" ")             


n = 5
for i in range(1, n+1):
    for j in range(1, i+1):
        print(i, end=" ")
    print()                      


for a in range(3,10,2):
    for b in range(1,a,2):
        print(a, end=" ")
    print()             


x = int(input("Enter the value of x: "))
n = int(input("Enter the value of n:"))
s = 0
for a in range(n+1):
    s += x**a
print("Sum of first", n, "terms: ", s)              


x = int(input("Enter he value of x: "))
y = int(input("Enter he value of y: "))
if x>y:
    smaller = y
else:
    smaller = x
for i in range(1,smaller+1):
    if((x%1==0) and (y%1==0)):
        hcf = i
lcm = (x*y)/hcf
print("HCF of", x, "and", y, "is", hcf) 
print("LCM of", x, "and", y, "is", lcm)                  


a = 10 
sum = 0
for x in range(1, a+1):
    #sum = sum + a
    print(x, end=" ")                       


a = 10 
sum = 0
for x in range(1, a+1,2):
    sum = sum+a
    print(x, end=" ")                      

a = 20
sum = 0
for x in range(2, a+1,2):
    sum = sum + a
    print(x, end=" ") 


n = 10
a = 0
b = 1
print(a,b, end=" ")
for i in range(1, n-1):
    c = a+b
    print(c, end=" ")
    a = b
    b= c               


x= 20 
y = 0 
while x>y:
    print(x,y)
    x = x-1
    y = y+1                   


l1 = [1,2,3,4,5,6,7,8,9,10]
l2 = [11,12,13]
#l1.append(0)
#l1.remove(2)
#l1.pop(1)
#l1.insert(3,100)
#l1.extend(l2)
#l1.clear()
#l1.reverse()
#l1.sort()
#l1.sort(reverse= True)
#print(l1.count(1))
print(l1)                           


for i in range(65,70):
    for j in range(65, i+1):
        print(chr(j), end=" ")
    print()

for i in range(70,65,-1):
    for j in range(65,i):
        print(chr(j), end=" ")
    print()

for i in range(70,65,-1):
    for j in range(70,i-1,-1):
        print(chr(j), end=" ")
    print()

for i in range(65,70):
    for j in range(65,i+1):
        print(chr(j), end=" ")
    print()

for i in range(65,70):
    for j in range(65,70):
        print(chr(j), end=" ")
    print()                          



line = input("Enter your line: ")
sub = input("Enter your substring: ")
length = len(line)
lensub = len(sub)
start = count = 0
end = length
while True:
    pos = line.find(sub,start,end)
    if pos != 1:
        count += 1
        start = pos + lensub
    else:
        break
    if start >= length:
        break
    print("Number of occurence of", sub, ":", count)                 


s                      


                      '''


    









