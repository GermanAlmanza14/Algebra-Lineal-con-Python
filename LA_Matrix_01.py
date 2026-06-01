#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Feb  9 20:22:06 2024

@author: ralmanza
"""

import sympy as sp
import numpy as np
import scipy.linalg as la
#from sympy import Matrix, latex
from fractions import Fraction

from sympy import *
x = Symbol('x')
symbols('x5:10')

# define matriz simbolica
M0 = Matrix(2,2,symbols('a_{{1:3}{1:3}}'))
M0


# Define la matriz
M1=Matrix([[3,2],[7,-2]]);M1

#  Matriz inversa
M1i=M1.inv();M1i

#  El vector 'b'
b1=Matrix([5,3]);b1

#  Producto Matriz-Vector (para verify)
M1i*b1

#  Planteando un SEL
SEL_M1=Matrix([[3,2,5],[7,-2,3]]);SEL_M1

#  Metodo Gauss-Jordan
SEL_M1.rref()


#####################################################
#       Ejemplo del Libro, sec 15.3 p. 592
#####################################################
#  Ejercicio 3

A=Matrix([[1,2,-3],[5,0,2],[1,-1,1]]);A
B=Matrix([[3,-1,2],[4,2,5],[2,0,3]]);B

#  Con estas matrices mostraremos que 
#       AxB es distinto de BxA 
#   En general decimos que las matrices no conmutan

# Aqui definimos C1 como el producto AxB
C1=A*B;C1

# Analogamente C2 como el producto BxA
C2=B*A;C2

# la suma es igual que el comando np.array() 
C=A+B;C


#####################################################
#       Metodo de Cramer 
#####################################################
#  Ejemplo 2 de clase

#   Matriz de coeficientes
A0=Matrix([[1, 2,0],[2,3,-2],[-1,0,6]]);A0
#   Matriz de resultados
b0=Matrix([-3,-10,9])

#Definimos las matrices A_i (cambiando la columna i por b)

A01=Matrix([[-3, 2,0],[-10,3,-2],[9,0,6]]);A01

A02=Matrix([[1, -3,0],[2,-10,-2],[-1,9,6]]);A02

A03=Matrix([[1, 2,-3],[2,3,-10],[-1,0,9]]);A03

#  Los Determinantes de A_1
dA0=A0.det();dA0

dA01=A01.det();dA01
dA02=A02.det();dA02
dA03=A03.det();dA03


# Aqui la solucion, los x_i
X01=dA01/dA0;X01
X02=dA02/dA0;X02
X03=dA03/dA0;X03

#   El verify AxX=b
#  Definimos el vector X
X0=Matrix([X01,X02,X03]);X0

#   Wiiiiii :-) 
A0*X0

###################################################
#       Metodo de Gauss-Jordan 3x3 
#####################################################
#  Ejemplo 2 de clase

#    Definimos la matriz aumentada (A|b)
A0gj=Matrix([[1, 2,0,-3],[2,3,-2,-10],[-1,0,6,9]]);A0gj
#   Reduccion G-J: Matriz diagonal ;-)
X0gj=A0gj.rref();X0gj




#   Mas tarde vamos a calcular transpuestas
# aqui la transpuesta de M1 (linea 25)
M1t=M1.transpose();M1t




Fraction(14,3)+2
3-Fraction(35,3)


26/20

5-2*Fraction(26,20)
Fraction(12, 5)/3

Fraction(1.3)

25-13


#