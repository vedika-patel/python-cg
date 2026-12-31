###Q-1
# text=input("enter the string:").lower()
# count=0
# for i in text:
#      if "a"<=i<="z":
#           count+=1
# print("letters:",count)
##Q-2
# text=input("enter the string:")
# Digit=0
# space=0
# for i in text:
#     if i==" ":
#         space+=1
#     if i.isdigit():
#         Digit+=1      
# print("digits =",Digit)
# print("space =",space)
##Q-3
# text = input("enter the string:")
# target = input("enter the count letter:").strip().lower()
# count = sum(1 for ch in text.lower() if ch == target)
# print(f"Count = {count}")
##Q-4
# string=input("enter the string:").lower().strip()
# count=0
# for ch in string:
#     if ch.isalpha():
#         count+=1
# print(count)
##Q-5
# str=input("enter the string:")
# count=0
# for i in str:
#     if i.isalpha() and i.lower() not in "aeiou":
#         count+=1
# print(count)
##Q-6
# str=input("enter the string:").strip()
# lower=0
# upper=0
# for i in str:
#     if i.islower():
#         lower+=1
#     if i.isupper():
#         upper+=1
# print("Uppercase:",upper)
# print("lowercase:",lower)
##Q-7
# str=input("enter the string:").lower().strip()
# vowels=0
# consonants=0
# for i in str:
#     if i.isalpha():
#         if i in "aeiou":
#             vowels+=1
#         else:
#             consonants+=1        
# print("vowels=",vowels)
# print("consonants=",consonants)     
##Q-8
# username=input("enter the username:")
# lower=0
# upper=0
# for ch in username:
#     if ch.islower():
#        lower+=1
#     if ch.isupper():
#         upper+=1
# print("upper:",upper)
# print("lower:",lower)
##Q-9
# nums = list(map(int,input().split()))
# print("total=",sum(nums))
##Q-10
# nums=list(map(int,input().split()))
# even=0
# odd=0
# for i in nums:
#     if i%2==0:
#         even+=1
#     else:
#         odd+=1
# print("even=",even)
# print("odd=",odd)           
##Q-11
# nums = list(map(int, input().split()))
# target = int(input())
# count = nums.count(target)
# print(f"Count = {count}")
##Q-12
# nums=list(map(int,input().split()))
# print("Highest:",max(nums))
# print("lowest:",min(nums))
# print("Differrnce=",max(nums)-min(nums))
##Q-13
# visitor=list(map(int,input().split()))
# a=max(visitor)
# print("Most visitors=",a)
# print("Day=",visitor.count(a))
##Q-14
# visitor=list(map(int,input().split()))
# a=min(visitor)
# print("lowest price=",a)
# print("tickets=",visitor.count(a))
##Q-15
# jump=list(map(int,input().split()))
# lognjump=max(jump)
# print("longest jump=",lognjump)
# print("count=",jump.count(lognjump))
##Q-16
# fastest=list(map(int,input().split()))
# time=min(fastest)
# print("fastest time=",time)
# print("count=",fastest.count(time))
##Q-17
# num=set(map(int,input().split()))
# print(*sorted(num))
##Q-18
# cities=set(map(str,input().split()))
# print("cities=",len(cities))
##Q-19
# booked=set(map(int,input().split()))
# seat=int(input())
# if seat in booked:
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
# print("Repeated scans =", count)
##Q-21
# person1 = set(input().split())
# person2 = set(input().split())
# common = person1 & person2
# print("Shared hobbies =", len(common))
##Q-22
# num1=set(input().split())
# num2=set(input().split())
# union=num1|num2
# list=list(union)
# print("Guest=",len(list))
##Q-23
# libery=set(input().split())
# print("Readers=",len(libery))
##Q-24
# ides=set(input().split())
# persel=input()
# if persel!=ides:
#     print("pending")
##Q-25
# name=input().split()
# marks=list(map(int,input().split()))
# zipss=dict(zip(name,marks))
# serch=input("enter the name:")
# if serch in zipss:
#     print(zipss[serch])
# else:
#     print("Not found")    
##Q-26
# product=input().split()
# price=list(map(int,input().split()))
# combo=dict(zip(product,price))
# serch=input("enter the serch product price:")
# if serch in combo:
#     print(combo[serch])
# else:
#     print("Not found")    
##Q-27
##Q-28
# name=input().split()
# marks=list(map(int,input().split()))
# pair=dict(zip(name,marks))
# top=max(pair,key=pair.get)
# print("Name=",top)
# print("Score=",pair[top])
##Q-29
# color=list(map(str,input().split()))
# print(color)
# for i in set(color):
#     print(i,"=",color.count(i))
##Q-31
# num=tuple(map(int,input().split()))
# [first,*rest,last]=num
# print("first=",first)
# print("last=",last)
##Q-32
# data=tuple(map(int,input().split()))
# [Date,Month,Year]=data
# print("Day =",Date)
# print("Month =",Month)
# print("Year =",Year)
#Q-33
# num=tuple(map(int,input().split()))
# print(num[:3])
##Q-34
# num=tuple(map(int,input().split()))
# cou=int(input("enter the counting num:"))
# print("pair =",num.count(cou))
##Q-35
# num=tuple(map(int,input().split()))
# findind=int(input("enter the num:"))
# print("Index =",num.index(findind))
##Q-36
# time=tuple(map(int,input().split()))
# print("Shortest =",min(time))
# print("Deliveries =",time.count(min(time)))
