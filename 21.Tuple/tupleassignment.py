#Problem 1
tuple=(4, 7, 9)
print(tuple)
#Problem 2 
tuple=("red", "blue", "green", "yellow")
print(tuple[0])
print(tuple[-1])
#Problem 3 
tuple=(12, 5, 8, 20, 3)
print(tuple[1])
#Problem 4
tuple=("apple", "mango", "pear")
print("mango"in tuple)
#Problem 5
tuple=(2, 4, 6, 8, 10, 12)
print(tuple[1:4])
# Problem 6
tuple1=(1, 3, 5)
tuple2=(2, 4)
print(tuple1+tuple2)
#Problem 7
tuple=("ha", "ho")
print(tuple*3)
#Problem 8
tuple=(5, 2, 5, 7, 5, 9)
print(tuple.count(5))
#Problem 9 
tuple=(14, 3, 9, 6)
print(max(tuple))
print(min(tuple))
print(sum(tuple))
#Problem 10
tuple=("Mina", 21, "Pune")
name,age,city=tuple
print(name)
print(age)
print(city)
#Problem 11
tuple=(3, 6, 9, 12, 15)
print(tuple[::-1])
#Problem 12 
tuple=(10, 20, 30, 40, 50)
first,*middel,last=tuple
print(first)
print(middel)
print(last)
#Problem 13
tuple=(8, 4, 6, 4, 2)
print(tuple.index(4))
#Problem 14
tuple=(5, 10, 15, 20)
tuple=tuple+(25,)
print(tuple)
#Problem 15
a = 7
b = 12
a, b = b, a
print(a)  
print(b)