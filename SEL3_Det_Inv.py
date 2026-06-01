#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Aug 27 21:34:53 2024

@author: ralmanza
"""


from sympy import *

#   SEL 3x3
# 2x + y - z = 8
# -3x - y + 2z = -11
# -2x + y + 2z = -3


#   Matriz de coeficientes
A=Matrix([[2,1,-1],[-3,-1,2],[-2,1,2]]);A
#   Vector b
b=Matrix([8,-11,-3]);b
#   Matriz aumentada
Ab=A.row_join(b);Ab
#   Reduccion Gauss-Jordan
Ab.rref()

#   Matriz inversa
Ai=A.inv();Ai

#   producto de A_inversa por el vector-b
Ai*b

#   Cramer's Rule
#   Definimos las matrices Ai
A1=Matrix([[8,1,-1],[-11,-1,2],[-3,1,2]]);A1

A2=Matrix([[2,8,-1],[-3,-11,2],[-2,-3,2]]);A2

A3=Matrix([[2,1,8],[-3,-1,-11],[-2,1,-3]]);A3

#   Calculo de determinantes

DetA=A.det();DetA
DetA1=A1.det();DetA1
DetA2=A2.det();DetA2
DetA3=A3.det();DetA3

X1=DetA1/DetA;X1
X2=DetA2/DetA;X2
X3=DetA3/DetA;X3


#   Producto de matrices, definimos 2 matrices

M1=Matrix([[2,1,-1],[-3,-1,2],[-2,1,2]]);M1
M2=Matrix([[1,2,-1],[2,3,-1],[5,1,3]]);M2

#   observemos que las matrices no conmutan
#   esto significa que M1*M2 es distinto a M2*M1
M1*M2

M2*M1

#   Se puede multiplicar matrices (nxm) * (mxk) = (nxk)
#       ejemplo (3x3) * (3x2)

#  Definimos la matriz (3x2)
N=Matrix([[-1,2],[3,-7],[2,3]]);N

#       ejemplo (3x3) * (3x2) el resultado es matriz de (3x2)
M1*N

#   wacha!!!
N*M1

#   Suma solo de misma dimension
M1+M2




######################################
#           partitioned matrix

from sympy import *


M=Matrix([[5,-3,1,0,0],[7,3,2,0,0],[1,-5,3,0,0],
          [9,6,4,-9,-5],[8,5,2,11,4]]);M


DetM=M.det();DetM

A1=Matrix([[5,-3,1],[7,3,2],[1,-5,3]]);A1

A4=Matrix([[-9,-5],[11,4]]);A4

DetA1=A1.det();DetA1
DetA4=A4.det();DetA4

DetA1*DetA4













#####################################

