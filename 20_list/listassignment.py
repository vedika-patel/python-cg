#Q-1
list=[12,7,19,4,25]
print("first:",list[0])
print("last:",list[-1])
#Q-2
list=["red" ,"blue", "green","yellow"]
print(list[2])
#Q-3
list=["bread","rice","pasta","soup","salad"]
print(list[-2])
#Q-4
list=[60,75,80,90]
list[1]=85
print(list)
#Q-5
list=[3,6,9,12,15,18]
print(list[:3])
#Q-6
list=['a','b','c','d','e']
print(list[2:])
#Q-7
list=[2,4,6,8,10,12,14]
print(list[0:7:2])
#Q-8
list=['p','y','t','h','o']
print(list[::-1])
#Q-9
list=[5,10,15]
list.append(20)
print(list)
#Q-10
list=[1,2,3]
list.extend([4,5])
print(list)
#Q-11
list=[4,2,4,7,4,9]
print(list.count(4))
#Q-12
list=[8,3,10,1,6]
list.sort()
print(list)
#Q-13
list=[
    [11,12,13],
    [21,22,23]
]
print(list[1][0])
#Q-14
list=[
    [1,2,3],
    [4,5,6]
]
for i in list:
    print(sum(i))
# Q-15
matrix1 = [
    [1, 2],
    [3, 4]
]
matrix2 = [
    [5, 6],
    [7, 8]
]
result = []
for i in range(2):
    row = []
    for j in range(2):
        total = matrix1[i][j] + matrix2[i][j]
        row.append(total)
    result.append(row)
for i in range(2):
    for j in range(2):
        print(result[i][j], end=" ")
    print()
