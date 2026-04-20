# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come unire array in numpy."""

import numpy as np

# ARRAY 1D
# ARRAY_SPLIT
arr = np.array([1,2,3,4,5,6])

arr2 = np.array_split(arr,2)
print(arr2)
# [array([1, 2, 3]), array([4, 5, 6])]

# se non è divisibile array_split lo riesce comunque a dividere
arr2 = np.array_split(arr,4)
print(arr2)
# [array([1, 2]), array([3, 4]), array([5]), array([6])]
# se volessimo accedere poi a questi array:
print(arr2[0]) # [1 2]
print(arr2[1]) # [3 4]
print(arr2[2]) # [5]
print(arr2[3]) # [6]

# SPLIT (divide solo se tutti gli array contengono lo stesso numero di elementi)
arr2 = np.split(arr,2)
print(arr2)
# [array([1, 2, 3]), array([4, 5, 6])]

# arr2 = np.split(arr,4)
# print(arr2)
# ValueError: array split does not result in an equal division

# ARRAY 2D
arr2d = np.array([[1,2],[3,4],[5,6],[7,8],[9,10],[11,12]])

arr3 = np.array_split(arr2d, 3)
print(arr3)
# [array([[1, 2],
#        [3, 4]]), array([[5, 6],
#        [7, 8]]), array([[ 9, 10],
#        [11, 12]])]

arr3 = np.array_split(arr2d, 4)
print(arr3)
# [array([[1, 2],
#        [3, 4]]), array([[5, 6],
#        [7, 8]]), array([[ 9, 10]]), array([[11, 12]])]

# lo stesso principio si usa per array di altre dimensioni

# SPLIT SUGLI ASSI
arr3 = np.array_split(arr2d, 3, axis=0)
print(arr3) # uguale a prima con axis=0
# [array([[1, 2],
#        [3, 4]]), array([[5, 6],
#        [7, 8]]), array([[ 9, 10],
#        [11, 12]])]

arr3 = np.array_split(arr2d, 2, axis=1)
print(arr3)
# [array([[ 1],
#        [ 3],
#        [ 5],
#        [ 7],
#        [ 9],
#        [11]]), array([[ 2],
#        [ 4],
#        [ 6],
#        [ 8],
#        [10],
#        [12]])]

# vsplit (verticale), hsplit (orizzontale), dsplit()
arr2dnuovo = np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12],[13,14,15],[16,17,18]])
arr4 = np.vsplit(arr2dnuovo, 3)
print(arr4)
# [array([[1, 2, 3],
#        [4, 5, 6]]), array([[ 7,  8,  9],
#        [10, 11, 12]]), array([[13, 14, 15],
#        [16, 17, 18]])]

arr4 = np.hsplit(arr2dnuovo, 3)
print(arr4) #stesso discorso di axis=1, come prima
# [array([[ 1],
#        [ 4],
#        [ 7],
#        [10],
#        [13],
#        [16]]), array([[ 2],
#        [ 5],
#        [ 8],
#        [11],
#        [14],
#        [17]]), array([[ 3],
#        [ 6],
#        [ 9],
#        [12],
#        [15],
#        [18]])]

# dsplit, funziona solo su array da 3d in poi
arr3d = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]],[[13,14,15],[16,17,18]]])
arr5 = np.dsplit(arr3d, 3)
print(arr5)
# [array([[[ 1],
#         [ 4]],

#        [[ 7],
#         [10]],

#        [[13],
#         [16]]]), array([[[ 2],
#         [ 5]],

#        [[ 8],
#         [11]],

#        [[14],
#         [17]]]), array([[[ 3],
#         [ 6]],

#        [[ 9],
#         [12]],

#        [[15],
#         [18]]])]
