#Level 4 – Strings
#Q-31
text=input("enter the text:").strip().lower()
print("output:",len(text))  
#Q-32
text=input("enter the text:").strip().lower()
for i in text:
    print(i,end=" ") 
#Q-33
text=input("enter the str:").strip().lower()
count=0
for i in text:
    if text.isalpha():
        if i  in "aeiou":
          count+=1
print("output:",count) 
#Q-34
text=input("enter the str:").strip().lower()
count=0
for i in text:
    if text.isalpha():
        if i  not in "aeiou":
          count+=1
print("output:",count)
#Q-35
text=input("enter the text:").strip()
print("output:",text.upper()) 
#Q-36
text=input("enter the text:").strip()
print("output:",text.lower()) 
#Q-37
text=input("enter the text:").strip().lower()
print("output:",text[::-1]) 
#Q-38
text=input("enter the text:").strip().lower()
revers=text[::-1]
if text==revers:
    print("palimdrom")
else:
    print("Not palimdrom")
#Q-39
text=input("enter the text:").strip().lower()
charcter="a"
print("output:",text.count(charcter)) 
#Q-40
text=input("enter the text:").strip().lower()
result=text.replace(" ","")
print(result)



