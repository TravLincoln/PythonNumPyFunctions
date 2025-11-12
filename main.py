import numpy as np


# Useful NumPy functions to know

# zeros() returns an array of 0's. Must pass in a shape

'''
# 3D array: 2 layers, 3 rows, 10 columns
array = np.zeros(shape=(2, 3, 10))
print(array)
'''



# ones() returns an array of 1's
'''
array = np.ones(shape=(2, 3, 10))
print(array)
'''



# full() returns an array based on the given value. Must provide shape and value
'''
array = np.full(shape=(2, 3, 10), fill_value=9)
print(array)
'''



# eye() creates an identity matrix filled with 0's and 1's
# useful for linear algebra and matrix math
'''
array = np.eye(3)
print(array)
'''



# empty() passes in an empty array. Must provide shape
# faster than using zeros() function if you plan on assigning values later
'''
array = np.empty((2, 3))
print(array)
'''



# arrange()
'''
array = np.arange(0, 100, 1) #start, stop, step. Default value for step is 1
print(array)
'''



# linspace() creates an array with evenly spaced values.
# Defining the number of points we want, but not in control of the intervals

array = np.linspace(0, 50, 3) # start, stop, num
print(array)