import numpy as np
twoDarry=np.array([[1,2,3,4],[3,4,5,6],[7,8,9,10]])
print(twoDarry)
def traverse(array):
    for i in range(len(array)):
        for j in range(len(array[0])):
            print(array[i][j])

traverse(twoDarry)
