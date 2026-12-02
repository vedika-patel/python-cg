#Practice Questions
#Q-1
list=[1,2,3,4,5]
print(list[0])
print(list[4])
#Q-2
list=[1,2,3,4,5]
list[1]=20
print(list)
#Q-3
list=[1,2,3,4,5]
for i in list:
    print(i,end=" ")
#Q-4
list=[1,2,3,4,5]
list.append([100,200])
list.insert(1,300)
list.extend([7,8,9])
print(list)
#Q-5
list=[1,2,3,4,5]
list.remove(3)
list.pop()
print(list)
#Q-6
list=[1,2,3,4,5]
print(1 in list)
#Q-7
list=[1,2,3,4,5,2]
print(list.count(2))
print(len(list))
#Q-8
list=[1,2,3,4,5,6,7,8,9,10]
list=list[0:5]
print(list)
#Q-9
list=[1,2,3,4,5,6,7,8,9,10]
list=list[1:10:2]
print(list)
#Q-10
list=[1,2,3,4,5]
list=list[::-1]
print(list)
#Q-11
matrix=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
print(matrix[1][1])
#Q-12
matrix=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
for row in matrix:
    for col in row:
        print(col,end=" ")
    print()
#Q-13

matrix = [
    [1, 2],
    [3, 4]
]
total = 0
for row in matrix:
    for element in row:
        total += element
print("Matrix:", matrix)
print("Sum of all elements:", total)
##Q-14
matrix = [
    [1, 2],
    [3, 4]
]
total = 0
for row in matrix:
    for element in row:
        total += element
print("Matrix:", matrix)
print("Sum of all elements:", total)


