#homework from lesson 1
import numpy as np

rows= int(input ('How many rows? '))
colums= int(input ('How many coloms? '))

print('Enter the elements of matrix 1')
#for adding or substracting, the shape of the matrixes should be the same
matrix1=[]
for i in range(rows):
    row= list(map(int, input().split()))
    matrix1.append(row)

print('Enter the elements of matrix 2')
matrix2=[]
for i in range(rows):
    row= list(map(int, input().split()))
    matrix2.append(row)

array1=np.array(matrix1)
array2=np.array(matrix2)

print('Choose the operation, press 1 for addition and 2 for substraction')
choice=int(input('Enter youre choice of operation '))

if choice==1:
    result= array1+array2
    print(result)
elif choice==2:
    result= array1-array2
    print(result)







