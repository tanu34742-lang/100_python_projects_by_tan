#CREATING AN ARRAY 

import array
my_array=array.array('i')
print(my_array)
my_arr=array.array('i',[1,2,3,4])
print(my_arr)

import numpy as np
array1=np.array([1,2,3,4])
print(array1)

#INSERTING AN ARRAY 

import array
arry=array.array('i',[1,2,3,4])
arry.insert(0,5)
arry.insert(5,6)
print(arry)


#ACCESSING ELEMENT 
from array import *
arr1=array("i",[1,2,3,4,5,6])
def accessElement(array,index):
    if index>=len(array):
        print("invalid")
    else:
        print(array[index])
accessElement(arr1,2)

#traverse
def traversearray(array):
    for i in array:
        print(i)
traversearray(arr1)

