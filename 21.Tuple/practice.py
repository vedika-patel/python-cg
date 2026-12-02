#Q-1
tuple=(1,2,3,4,5)
print(tuple)
#Q-2
tuple=("vedika",19,"himmatnager")
print(tuple)
#Q-3
tuple=("mango","banana","apple","pine-apple","kevi","grapes")
print(tuple[0],tuple[2],tuple[-1])
#Q-4
tuple=(1,2,3,4,5,6,7,8,9,10)
print(tuple[2:6])
#Q-5
tuple=(1,2,3,4,5,6)
print(tuple[::-1])
#Q-6
tuple1=(1,2,3)
tuple2=(4,5,6)
print(tuple1+tuple2)
#Q-7
tuple=(1,2,3)
print(tuple*3)
#Q-8
tuple=(10,20,30)
tuple=tuple +(50,)
print(tuple)
#Q-9
tuple=(10,20,30,10,40,10)
print(tuple.count(10))
#Q-10
tuple=(90,48,26,59,30)
print(max(tuple))
print(min(tuple))
print(sum(tuple))
#Q-11
tuple=(1,2,3,4,5)
for i in tuple:
    print(i)
#Q-12
tuple=(10)
print(type(tuple))
#Q-13
# tuple=(1,2,3,4,5)
# tuple[0]=10
# print(tuple)//type error
#Q-14
tuple=("vedika",19,"himmatnage")
name,age,city=tuple
print(name)
print(age)
print(city)
#Q-15
a = 10
b = 20
a, b = b, a
print("a =", a)  
print("b =", b)  