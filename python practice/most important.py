##Q-3
# text = input().lower()
# letter = input().lower()
# print("Count =", text.count(letter))
##Q-4
# word=input("enter the string:").lower().strip()
# count=0
# for i in word:
#    if i.isalpha():
#       count+=1
# print("vowel=",count)      
##Q-6
# word=input("enter the string:").strip()
# upper=0
# lower=0
# for i in word:
#    if i.islower():
#       lower+=1
#    if i.isupper():
#       upper+=1
# print("Uppercase=",upper)
# print("lowercase=",lower)     
#Q-7
# str=input("enter the string:").lower().strip()
# Vowels=0
# Consonants=0
# for i in str:
#     if i.isalpha():
#         if i in "aeiou":
#             Vowels+=1
#         else:
#             Consonants+=1
# print("Vowel=",Vowels)  
# print("Cosonanat=",Consonants) 
##Q-10
# numbers = list(map(int, input().split()))
# even = 0
# odd = 0
# for n in numbers:
#     if n % 2 == 0:
#         even += 1
#     else:
#         odd += 1

# print("Even =", even)
# print("Odd =", odd)
##Q-12
# numbers = list(map(int, input().split()))
# high = max(numbers)
# low = min(numbers)
# print("Highest =", high)
# print("Lowest =", low)
# print("Difference =", high - low)
##Q-13
# numbers = list(map(int, input().split()))
# highest = max(numbers)
# print("Most visitors =", highest)
# print("Days =", numbers.count(highest))
##Q-17
# numbers = set(map(int, input().split()))
# print(*sorted(numbers))
##Q-19
# seats = set(map(int, input().split()))
# search = int(input())
# if search in seats:
#     print("Booked")
# else:
#     print("Available")
##Q-20
# barcodes = list(map(int, input().split()))
# scanned = set()
# count = 0
# for code in barcodes:
#     if code in scanned:
#         count += 1
#     else:
#         scanned.add(code)
# print("Repeat scans =", count)
##Q-21
# a = set(input().split())
# b = set(input().split())
# print("Shared hobbies =", len(a & b))
##Q-22
# a = set(input().split())
# b = set(input().split())
# print("Guests =", len(a | b))
##Q-25
# names = input().split()
# marks = list(map(int, input().split()))
# students = dict(zip(names, marks))
# search = input()
# print(students.get(search, "Not found"))
##Q-27
# names = input().split()
# stock = list(map(int, input().split()))
# products = dict(zip(names, stock))
# name, quantity = input().split()
# products[name] += int(quantity)
# print(name, "=", products[name])
##Q-28
# names = input().split()
# scores = list(map(int, input().split()))
# students = dict(zip(names, scores))
# top = max(students, key=students.get)
# print("Name =", top)
# print("Score =", students[top])
##Q-29
# words = input().split()
# count = {}
# for word in words:
#     count[word] = count.get(word, 0) + 1
# for word, total in count.items():
#     print(word, "=", total)
##Q-30
# votes = input().split()
# candidate = input()
# count = {}
# for name in votes:
#     count[name] = count.get(name, 0) + 1
# print("Votes =", count.get(candidate, 0))
##Q-32
# t = tuple(map(int, input().split()))
# day, month, year = t
# print("Day =", day)
# print("Month =", month)
# print("Year =", year)
##Q-34
# sizes = tuple(map(int, input().split()))
# search = int(input())
# print("Pairs =", sizes.count(search))
##Q-35
# numbers = tuple(map(int, input().split()))
# target = int(input())
# if target in numbers:
#     print("Index =", numbers.index(target))
# else:
#     print("Index = -1")
# String
# ch.isalpha()
# ch.isdigit()
# ch.isupper()
# ch.islower()

# # List
# max(numbers)
# min(numbers)
# numbers.count(x)

# # Set
# a & b
# a | b
# s.add(x)

# # Dictionary
# dict(zip(a, b))
# d.get(key, 0)
# max(d, key=d.get)
# d.items()

# # Tuple
# t.count(x)
# t.index(x)
# day, month, year = t
# s = "Hello Python World"t
# # print(s.split())
# print(s.strip())