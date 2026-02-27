'''
a = {}
for i in range(0,2):
    r = int(input("Enter Roll No.: "))
    m = int(input("Enter the marks: "))
    a[r] = m
print(a)    


a = {}
for i in range(0,4):
    r = int(input("Enter Roll No.: "))
    m = int(input("Enter the marks: "))
    a[r] = m
if a[2] == 75:
    print("Yes") 
else:
    print("No")
print(a)           



a = {}
for i in range(0,4):
    name = input("Enter name: ")
    phone = int(input("Enter the phone: "))
    a[name] = phone
for name in a:
    print(name)
    print(a[name])    



a = {}
for i in range(0,4):
    r = int(input("Enter roll no.: "))
    m = float(input("Enter the marks: "))
    a[r] = m
for i in a:
    if a[i] == 89.9:
        print("Yes")
        break
else:
    print("No")  



d = {
    1: 12,
    2: 65,
    3: 70
}    
n = int(input("Enter the number you want to search "))
for i in range(0,3):
    if n == i:
        d.pop(i)        
print(d)



l = []
d = {
    "Win1": 100,
    "Win2": 300,
    "Win3": 200
}
a = max(d.values())
print(a)



d = {
    "Preeti" : {"Age" : 20 , "Salary" : 100000},
    "Neha" : {"Age" : 20 , "Salary" : 100000}
    }
for name in d:
    print(name)
    print(d[name]["Age"])
    print(d[name]["Salary"])



d = {
    1: 100,
    2: 200,
    3: 300
}
n = int(input("Enter the number of student's date you want to insert: "))
for i in range(0,n):
    roll_no = int(input("Enter the Roll No.: "))
    marks = int(input("Enter the Marks: "))
    d[roll_no] = marks
print(d) 



d = {}
l1 = [1,2,3]
l2 = [4,5,6]
for i in range(0,2):
    d[l1[i]] = l2[i]
print(d)



numbers = {1:111,2:222,3:333}
a = max(numbers.keys())
print(a)



l = ["A", "B", "C","D"]
D = {}
a = D.fromkeys(l,2500)
print(a)



new_dict = {}
for i in range(10):
    new_dict.setdefault(i)
print("Dictionary is", new_dict) 



d = input("Enter a Line: ")
char_count = {}
for ch in d:
    if ch in char_count:
        char_count[ch] += 1
    else:
        char_count[ch] = 1
print(char_count)    



num_dict = {
    '0':"Zero", '1': "One", '2':"Two", '3':"Three",'4':"Four",'5':"Five",'6':"Six",'7':"Seven"
    ,'8':"Eight",'9':"Nine",'10':"Ten"
}
number = input("Enter a number: ")
for digit in number:
    print(num_dict[digit], end=" ")



Students = {}
for i in range(1):
    roll = int(input("Enter Roll Number: "))
    name = input("Enter name: ")
    marks = int(input("Enter the marks "))
    grade = input("Enter the Grade: ")
    Students[roll] = {'name' : name, 'marks': marks, 'grade': grade}
print(Students) 



x = {'K1': 'V1', 'K2': 'V2', 'K3':'V3'}
inverted_x = {}
for key in x:
    val = x[key]
    inverted_x[val] = key
print(inverted_x) 



D1 = {'A':1,'B':2,'C':3,'D':4}
D2 = {'B':10,'C':20,'D':30,'E':40}
common = []
for key in D1:
    if key in D2:
        common.append(key)
print("Common Keys: ", common)   



D1 = {'a':10,'b': 20, 'c': 30}
found = False 
keys = list(D1.keys())
for i in range(len(keys)):
    for j in range(i+1, len(keys)):
        if D1[keys[i]] == D1[keys[j]]:
            found = True
if found:
    print("Two keys have same values.")
else:
    print("No")                



d1 = {1:11,2:12}
d2 = {1:11,2:12,3:13,4:14}
is_contained = True
for key in d1:
    if key not in d2 or d1[key] != d2[key]:
        is_contained = False
if is_contained:
    print("d1 is contained in d2") 
else:
    print("d1 is not contained in d2")   



n = int(input("Enter number: "))
rev = 0
while n > 0:
    rev = rev*10 + n%10
    n //= 10
print(rev)    
'''



