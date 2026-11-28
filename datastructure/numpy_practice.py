from numpy import *

val = array([1,3,5,8,99, 'Hello'])

print(val)

arr1 = linspace(10, 20, 5 )
print(arr1)


arr2 = logspace(10, 20, 5)
print(arr2) 

arr3 = arange(10, 20, 2)
print(arr3)


print("\n------- multi dimensional arrays -------")

twoDArray = array([[1,2,3],[4,5,6],[7,8,9]])
print(twoDArray)

threeDArray = array([[[1,2],[3,4]],[[5,6],[7,8]]])

print(threeDArray)