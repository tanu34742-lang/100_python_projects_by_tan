import numpy as np
twod_arry=np.array([ [1,2,3,4]  ,  [5,6,7,8]  , [9,10,11,12]])
print(twod_arry)

def linear_search(array,value):
    for i in range(len (array)): 
        for j in range(len(array[0])):
            if array[i][j]==value:
                return("valid value of i and j ")+str(i)+" "+str(j)
    return "invalid"
print(linear_search(twod_arry,4))

#time complexity will be O(N^2) when number of rows i and no of column j are equal 
# otherwise O(mn)
