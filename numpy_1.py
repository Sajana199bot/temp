# key difference numpy,array
import numpy as np
python_list = [10,20,30,40]
numpy_array = np.array([10,20,30,40])
print(python_list)
print(numpy_array)

# type difference 
print(type(python_list))
print(type(numpy_array))

# speed difference 
# python list -must write in a loop 
marks_list =[45,78,92,60,55]
result_list = []
for mark in marks_list:
    result_list.append(mark+10)
print(result_list)

# numpy array -no loop needed 
marks_array =np.array([45,78,92,60,55])
result_array = marks_array+10
print(result_array)

# visualising the dimensions

arr_0d = np.array(42)
arr_1d = np.array([45,78,92,60])
arr_2d = np.array([[45,78],[92,60]])
arr_3d = np.array([[[1,2],[3,4]],[[5,6],[7,8]]])

print("-------this is the 0d array output------")
print(arr_0d)
print("-------this is the 1d array output------")
print(arr_1d)
print("-------this is the 2d array output------")
print(arr_2d)
print("-------this is the 3d array output-------")
print(arr_3d)

# rule 1-int+float-everything become float
arr = np.array([1,2,3.5])
print(arr)

print(arr.dtype)

# rule 2 int/float+string =everything become string

arr2 = np.array([10,20,"arjun"])
print(arr2)


print(arr2.dtype)

# rule 3 =int+bool-everything become int

arr3 = np.array([5,10,True,False])
print(arr3)
print(arr3.dtype)

# specifying datatype manually 

marks=np.array([45,78,92],dtype=float)
print(marks)
print(marks.dtype)

marks2=np.array([45.7,78.9,92.1],dtype=int)
print(marks2)
print(marks2.dtype)

# ways to create array 
# method 1 np.array()

student_marks =np.array([45,78,92,60,55])
print(student_marks)

class_marks =np.array([
    [45,78,92],
    [60,55,88],
    [72,91,67]
])
print(class_marks)

# method 2

empty_marks=np.zeros(5)
print(empty_marks)

empty_table= np.zeros((3,4))
print(empty_table)

# method3

attendence=np.ones(8)
print(attendence)

# method4
roll_numbers=np.arange(1,11)
print(roll_numbers)

even_marks=np.arange(0,101,10)
print(even_marks)
# reshape with 2rows and 5 coloums 

roll_numbers=np.arange(1,11).reshape(2,5)
print(roll_numbers)  

# method5
percentages=np.linspace(0,100,5)
print(percentages)

# 6values-2raws*3 col reshape
percentages=np.linspace(0,1000,6).reshape(2,3)
print(percentages)

# method6
fees=np.full(5,1500)
print(fees)
# reshape 3 rows and 3 col 
grade_grid=np.full((3,3),250)
print(grade_grid)

# method 7 identity matrix
# 3rows and col -1 showing diagonally 
identity=np.eye(4)
print(identity)

# method 8 
# np.random.rand()-random float values given 

random_floats=np.random.rand(20)
print(random_floats)

# np.random.randint-intiger value high is not included 

dice_rolls=np.random.randint(1,7,5)
print(dice_rolls)

random_marks=np.random.randint(35,101,(3,4))
print(random_marks)

# array=arr.ndim ,arr.shape ,arr.size,arr.dtype
# arr.ndim=dimension
# arr.shape=shape-table or rows 
# arr.size-no of values 
# arr.dtype-datatype

# indexing,slicing and filtering 
# indexing 

import numpy as np 
marks = np.array([45,78,92,60,55,83])
print(marks[0])
print (marks[2])
print(marks[5])

# neagtive indexing 

print(marks[-1])
print(marks[-2])

# slicing

# start is included stop is not included 

marks=np.array([45,78,92,60,55,83,70])

print(marks[1:4])
print(marks[0:3])
print(marks[4:])
print(marks[:3])
print(marks[:])

# slicing with a step

print(marks[::2])
print(marks[1::2])
# print(marks[::-1]) reversed array

# slicing gives a view not a copy

original=np.array([10,20,30,40,50])
sliced=original[1:4]
sliced[0]=99

print(original)
print(sliced)

# copy 

original2=np.array([10,20,30,40,50])
copied=original2[1:4].copy()
copied[0]=99
print(original)
print(copied)

class_marks=np.array([
    [78,65,90],
    [60,82,55],
    [91,74,83]
])

print(class_marks[0,0])
print(class_marks[1,2])
print(class_marks[2,1])
print(class_marks[0,-1])
print(class_marks[-1,-1])

# accesing an entire row
print(class_marks[1])
print(class_marks[1,:])

# accesing an entire coloumn 

print(class_marks[:,0])
print(class_marks[:,2])

# print(class_marks[1:2,0:1])  this means 1:2 means 1st row 0th col

marks=np.array([
    [10,20,30,40],
    [50,60,70,80],
    [90,100,110,120]
])

# selecting specific rows 
print(marks[0:2,:])

# se;ectinf specinfic colomns 

print(marks[:,1:3])

print(marks[0:2,1:3])

# boolean indexing based on condition

marks =np.array([45,78,92,33,60,55,88,29])
condition=marks>=50
print(condition)

# step 2
passed =marks[condition]
print(passed)

# you can also type in oneline 
print(marks[marks>=50])

# examples
print(marks[marks>80])
print(marks[marks<40])

# combining 2 conditions -conditioning filtering 
# and 

marks=np.array([45,78,92,33,60,55,88,29])

first_class=marks[(marks>=50) & (marks<=80)] 
print(first_class)

# or

extreme=marks[(marks<35)| (marks>85)]
print(extreme)

# boolean indexing on 2d arrays 

student_data =np.array([
    [45,78,92],
    [33,55,48],
    [72,91,88],
    [29,41,55]
])

print(student_data[student_data>60])

# fancy indexing 

marks=np.array([45,78,92,60,55,83,70])
print(marks[[3,0,5]])
print(marks[5])

print(marks[[0,2,5]])
print(marks[[5,0,3]])

# fancy indexing in 2d array- selecting specific rows 

student_data =np.array([
    [45,78,92],
    [33,55,48],
    [72,91,88],
    [29,41,55]
])

print(student_data[[0,2]])

print(student_data[[1,3]])

# rows coloumns -selecting position instaed of columns 
arr=np.array ([
    [10,20,30,40],
    [50,60,70,80],
    [90,100,110,120]])


rows=[0,2,1]
cols=[1,3,0]

# 0th row 1st position
result= arr[[0,1,2],[1,3,0]]

print(result)
print(arr[[2,0]])
print(arr[:,[0,3]])

# arithamatic operations 

marks=np.array([45,78,92,60,55])

print(marks+5)
print(marks-5)
print(marks*2)
print(marks/2)
print(marks**2)

maths_marks=np.array([78,65,90,55,72])
science_marks=np.array([82,70,88,60,68])

total_marks=maths_marks+science_marks
print(total_marks)

difference=science_marks-maths_marks
print(difference)

prodcut=maths_marks*science_marks
print(prodcut)

total=np.array([445,390,500,418,460])
percent=(total/500)*100
print(percent)

# aggregiation 

student_marks=np.array([45,78,92,60,55,83,70,49,91,66])

print(np.sum(student_marks))
print(np.min(student_marks))
print(np.max(student_marks))
print(np.mean(student_marks))
# median -miidile value 
print(np.median(student_marks)) 
print(np.std(student_marks))


# aggregiation -2darray


class_marks =np.array ([
    [78,65,90],
    [55,82,70],
    [91,74,68]
])

print(np.sum(class_marks))

# axis=0

print(np.sum(class_marks,axis=0))
print(np.sum(class_marks,axis=1))