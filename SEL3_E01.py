#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Aug  9 18:20:53 2024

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


#   Para la representacion grafica necesitamos la solucion explicita
rAb,vA1=Ab.rref()
sAb=rAb[:, -1];sAb

x1=sAb[0]
x2=sAb[1]
x3=sAb[2]

#########################################################
#               Representacion grafica
#########################################################

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

#       SEL 3x3
# 2x + y - z = 8
# -3x - y + 2z = -11
# -2x + y + 2z = -3

# Define las coordenadas // region de grafica
x = np.linspace(-5, 5, 400)
y = np.linspace(-5, 5, 400)
X, Y = np.meshgrid(x, y)

# Define the three planes
Z1 = (8 - 2*X - Y) / -1
Z2 = (-11 + 3*X + Y)/2
Z3 = (-3 + 2*X - Y)/2

#       Ambiente de R3
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
#       planos
ax.plot_surface(X, Y, Z1, alpha=0.5,color='red')
ax.plot_surface(X, Y, Z2, alpha=0.5,color='blue')
ax.plot_surface(X, Y, Z3, alpha=0.5,color='green')

#  solution point  (x1,x2,x3)
ax.scatter3D(x1,x2,x3,'ro')

#  Coordenadas del punto (x1,x2,x3)
ax.plot([x1,x1,0],[x2,0,0],[0,0,0], lw=1, c="k",linestyle='dashed',)
ax.plot([x1,0,0],[x2,x2,0],[0,0,0], lw=1, c="k",linestyle='dashed',)
ax.plot([x1,x1,x1],[x2,x2,x2],[0,0,x3], lw=1, c="k",linestyle='dashed',)

# Labels and viewing angle
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')

# Set the limits for the axes (optional)
ax.set_xlim([0, 5])
ax.set_ylim([0, 5])
ax.set_zlim([0, -5])


plt.show()







#