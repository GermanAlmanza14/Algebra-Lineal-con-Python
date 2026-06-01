#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Sep 25 12:44:50 2024

@author: ralmanza
"""

import sympy as sp


#   Define la matriz
A1=sp.Matrix([[2,2],[5,-1]]);A1
#   Calcula los Eigenvalues, Sabemos que son 2.
A1.eigenvals()
#   por tanto definimos dos variables (v1i) por cada eigenvalue
v11,v12= A1.eigenvals()
v11
v12
#   Calcula los Eigenvectors
A1.eigenvects()
#   Arroja 3 elementos: 0-eigenvalue, 1-multiplicidad y 2-eigenvector
#   por tanto definimos dos variables (v1i) por cada eigenvalue
VL11,VL12= A1.eigenvects()
VL11[2]
VL12[2]

# Define la matriz P -de Eigenvectors
P1=sp.Matrix([[-2,1],[5,1]]);P1

#  Matriz inversa
P1i=P1.inv();P1i

D1=P1i*A1*P1;D1




# import sympy as sp

# # Define a matrix
# A = sp.Matrix([
#     [4, 1, 6],
#     [2, 5, 1],
#     [6, 3, 2]
# ])

# # Compute the eigenvectors
# eigenvectors = A.eigenvects()

# # Display the eigenvectors
# eigenvectors

# # Extract eigenvectors only
# eigenvectors_list = [vec for eigenval, mult, vecs in eigenvectors for vec in vecs]
# eigenvectors_list
