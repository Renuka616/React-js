# Reverse a String
s = "Python"
rev = s[::-1]
print(rev)

# Check if a String is Palindrome

s = "madam"
if s == s[::-1]:
    print("palindrome")
else:
    print("not palindrome")    


# factorial of a number
n = 5
fact = 1
for i in range(1,n+1):
    fact = fact * i
print(fact)


# fibonacci series
n = 10
a,b = 0,1
for i in range(1,n):
    print(a, end = " ")
    a,b = b,a+b

# given number is prime or not 
input = 17
is_prime = True
if input > 2:
    is_prime = False
else:
    for i in range(2,int(input**0.5)+1):
        if input % i == 0:
            is_prime = False
            break
if is_prime:
    print("prime")
else:
    print("not")


# Even or odd
num = 12
if num % 2 == 0:
    print("even")
else:
    print("odd")    

# reverse a num
n = 123
rev = 0
while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10
print(rev)                    

# sum of a number
n = 123
sum_value = 0
while n > 0:
    digit = n % 10
    sum_value = sum_value + digit
    n = n // 10
print(sum_value) 

# count of a digits
n = 123456
count = 0
while n > 0:
    count += 1
    n = n // 10
print(count) 


n = 153
total = 0
original = n
while n > 0:
    digit = n % 10
    total = total + digit ** 3
    n = n // 10
if original == total:
    print("Armstrong")    
else:
    print("not Armstrong")    

# largest number
l = [1,2,3,4,5]
max = l[0]    
for i in l:
    if i > max:
        max = i
print(max)        

# find the smallest number
l = [1,2,3,4,5]
min = l[0]    
for i in l:
    if i < min:
        min = i
print(min) 

# find second largest number
l = [1,2,3,4,5]
temp = list(set(l))
temp.sort()
print(temp[-2])

# perfect number : sum of factors = n and exclude number itself
n = 6
total = 0
for i in range(1,n):
    if n % i == 0:
        total += i
if total == n:
    print("perfect")
else:
    print("not perfect")            

# count vowels in a string
s = "programming"
vowels = "aeiouAEIOU"
count = 0
for i in s:
    if i in vowels:
        count += 1
print(count)        

# count constants in a string
s = "programming"
vowels = "aeiouAEIOU"
count = 0
for i in s:
    if i not in vowels and i.isalnum():
        count += 1
print(count) 


# count character frequency
s = "banana"
freq = {}
for i in s:
    freq[i] = freq.get(i,0)+1
print(freq)    

# check two strings are anagram or not
s1 = "listen"
s2 = "silent"
if sorted(s1) == sorted(s2):
    print("anagram")
else:
    print("not anagram") 

# remove duplicate characters
s = "programming"
result = ""
for i in s:
    if i not in result:
        result += i
print(result)         

# First non-repeating character
s = "swiss"
result = {}
for i in s:
    result[i] = result.get(i,0)+1
print(result)  
for i in s:
    if result[i] == 1:
        print(i)
        break


s = "banana"
for i in s:
    if s.count(i) == 1:
        print(i)
        break
else:
    print("not repeating char")    

# Reverse each word in a string
s = "python programming"
result = s.split()
print(result)
output = []
for i in result:
    rev = "".join(reversed(i))
    output.append(rev)
print(" ".join(output))    

# check a string is substring or not
s = "Hello World"
sub = "world"
if sub in s:
    print("substring")
else:
    print("not a substring")    

# Remove duplicates from a list
l = [1,2,3,1,2,3,3,4,5]
unique = list(set(l))
print(unique)

duplicates = [1,2,3,1,1,2,2,3,3,4,5]

unique = []
for i in duplicates:
    if i not in unique:
    
        unique.append(i)

print(unique)        

l1 = [1,2,3]
l2 = [2,3,4]
result = []
for i in l1:
    if i in l2:
        result.append(i)
print(result)        

# find missing numbers in a list
ll = [1,2,3,5]       
n = 5
actual = n *(n+1)//2
total = sum(ll)
missing = actual - total
print(missing)

# sort a list in ascending or descending
numbers = [1,2,4,3,5]
numbers.sort()
print(numbers)


numbers = [1,2,4,3,5]
numbers.sort(reverse=True)
print(numbers)

# second largest number in a list without built-in functions
l = [10,45,23,89,12]
largest = second = float("-inf")
for i in l:
    if i > largest:
        second = largest
        largest = i
    elif i > second and i != largest:
        second = i  
print(second)     

# check if a list sorted in ascendending order 

l = [20,30,40,50]
for i in range(1,len(l)-1):
    if l[i] == l[i+1]:
        print("bot sorted")
        break
    else:
        print("sorted") 

# two sum problem
l = [1,2,3,4,5]
target = 5
for i in range(1,len(l)):
    for j in range(i,len(l)-1):
        if l[i]+l[j] == target:
            print(i,j)



# two sum problem
l = [1,2,3,4,5]
target = 6
seen = {}
for i, num in enumerate(l):
    complement = target - num

    if complement in seen:
        print(seen[complement], i)

    seen[num] = i



l = [10, 20, 30, 40, 50, 60, 70]
target = 50
low = 0
high = len(l)-1
while low <= high:
    mid = (low+high) // 2
    if l[mid] == target:
        print(f"element is found : {mid}")
        break
    if target < l[mid]:
       high = mid - 1
    elif target > l[mid]:
       low = mid + 1
else:
    print("Element not found")         

s = "{[()]}"
stack = []
pairs = {
    ')':'(',
    ']':'[',
    '}':'{'
}
for i in s:
    if i in '([{':
        stack.append(i)
    elif i in ')]}':
        if not stack or stack[-1] != pairs[i]:
            print(False)
            break
        stack.pop() 
else:
    print(len(stack)==0)       

# find the duplicate number
l = [1,2,3,4,5,2,3]
for i in l:
    if l.count(i) > 1:
        print(i)
        break


# Longest Substring Without Repeating Characters 
# s = "abcabcbb"
# length = 0 
# for i in range(len(s)):
#     seen = set()
#     for j in range(i,len(s)):
#         if s[j] in seen:
#             break
#         seen.add(s[j])
#         length = max(length, j - i + 1)
# print(length)                   

# kadanes algo
# find the longest continuous sub string 
arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
current = 0
maximum_arr = arr[0]
for num in arr:
    current += num
    maximum_arr = max(maximum_arr,current)
    if current < 0:
        current = 0
print(maximum_arr)            

    
