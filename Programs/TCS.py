'''
Docstring for Programs.TCS

n = [1,2,3]
a = len(n)
b = 3

# Print all subarrays
for i in range(a):
    for j in range(i, a):
        print(sorted(n[i:j+1]))

# Print number of subarrays
print(b*(b+1)//2)

# Print Maximum Subarray sum (Kadane)
c = 0
maxi = n[0]

for x in n:
    c += x
    maxi = max(maxi, c)
    if c < 0:
        c = 0

print(maxi)

# Subarray with given sum
arr = [1, 4, 20, 3, 10, 5]
target = 33



arr = [1, 4, 20, 3, 10, 5]
target = 33

i = 0
curr = 0

for j in range(len(arr)):
    curr += arr[j]

    while curr > target:
        curr -= arr[i]
        i += 1

    if curr == target:
        print(True)
        break

else:
    print(False)

    
# Longest subarray with sum = k
arr = [10, 5, 2, 7, 1, 9]
k = 15

d ={}
s = 0
ans = 0

for i in range(len(arr)):
    s += arr[i]

    if s == k:
        ans = i+1

    if s-k in d:
        ans = max(ans, i-d[s-k])

    if s not in d:
        d[s] = i

print(ans)


arr = [1, 1, 1]
k = 2

from collections import defaultdict
d = defaultdict(int)
d[0] = 1

s = 0
count = 0

for x in arr:
    s += x
    count += d[s-k]
    d[s] += 1

print(count)



# Minimum size subarray sum >= k
arr = [2, 3, 1, 2, 4, 3]
k = 7

i = 0
s = 0
ans = float('inf')

for j in range(len(arr)):
    s += arr[j]
    while s >= k:
        ans = min(ans, j-i+1)
        s -= arr[i]
        i += 1

print(ans)


arr = [2, 3, -2, 4]
maxp = minp = result = arr[0]

for x in arr[1: ]:
    temp = max(x, maxp*x, minp*x)
    minp = min(x, maxp*x, minp*x)
    maxp = temp
    result = max(result, maxp)

print(result) 

'''

num = int(input("Enter number: "))
total = 0

for i in range(1, num):
    if num % i == 0:
        total += i

if total == num:
    print("Perfect Number")
else:
    print("Not Perfect Number")



