# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come unire array in numpy."""

import numpy as np

# CONCATENATE
# concatenate 1D
arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])

arr = np.concatenate((arr1,arr2))
print(arr) #[1 2 3 4 5 6]

# concatenate 2D
arr3 = np.array([[1,2],[3,4]])
arr4 = np.array([[5,6],[7,8]])

arr = np.concatenate((arr3,arr4)) # è come se scrivessimo axis = 0, sottointeso
print(arr)
# [[1 2]
#  [3 4]
#  [5 6]
#  [7 8]]

arr = np.concatenate((arr3,arr4), axis=1)
print(arr)
# [[1 2 5 6]
#  [3 4 7 8]]

# dove per asse viene inteso:
# ([[1,2] stessa asse di sotto,[3,4]]) stessa asse di sotto
# ([[5,6] stessa asse di sopra,[7,8]]) stessa asse di sopra

# STACKING (stack normale, hstack = stack orizzontale, vstack = stack verticale, dstack = stack)
arr5 = np.array([1,2,3])
arr6 = np.array([4,5,6])

arrConc = np.concatenate((arr5,arr6)) # axis = 0 sottointeso
arrStack = np.stack((arr5,arr6)) # axis = 0 sottointeso

print(arrConc)
# [1 2 3 4 5 6]
print(arrStack) # stack li mette uno sopra l'altro
# [[1 2 3]
#  [4 5 6]]

# arrConc = np.concatenate((arr5,arr6), axis = 1)
# numpy.exceptions.AxisError: axis 1 is out of bounds for array of dimension 1
# print(arrConc)
arrStack = np.stack((arr5,arr6), axis = 1) # asse 1 come dimensione
print(arrStack)
# [[1 4]
#  [2 5]
#  [3 6]]

print()
# stesso ragionamento di prima
# tutte queste operazioni di stack si possono velocizzare con hstack, vstack e dstack
# così axis non ci serve più
arrStack = np.hstack((arr5,arr6))
print(arrStack)
# [1 2 3 4 5 6]

arrStack = np.vstack((arr5,arr6))
print(arrStack)
# [[1 2 3]
#  [4 5 6]]

arrStack = np.dstack((arr5,arr6))
print(arrStack)
# [[[1 4]
#   [2 5]
#   [3 6]]]
