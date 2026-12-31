##Level 5 – More string practice
##Q41
# text=input("enter the text:").split()
# ch=print(text)
# print(ch)
##Q-42
# text=input("enter the text:").split()
# print("output:",text.replace("a","e"))
##Q-43
# text=input("enter the text:").strip().lower()
# ch=input("enter the chercter:")
# if ch in text:
#     print("true")
# else:
#     print("false")    
##Q-44
# text=input("enter the string:")
# ch=input("enter the string:").lower()
# print(ch==text)
##Q-45
# text=input("enter the string:").strip()
# count=0
# for ch in text:
#     if ch.isdigit():
#         count+=1
# print("Output",count)
##Q-46
# word=input("enter the string:").strip()
# count=0
# for ch in word:
#     if ch.isupper():
#         count+=1
# print("output:",count)        
##Q-47
# word=input("enter the string:").strip()
# count=0
# for ch in word:
#     if ch.islower():
#         count+=1
# print("output:",count) 
##Q-48
# word=input("enter the string:").strip()
# for ch in word:
#     if ch.isalpha():
#         if ch not in "aeiou":
#            print("output:",ch)
