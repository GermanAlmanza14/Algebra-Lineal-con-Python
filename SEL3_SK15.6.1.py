#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Aug  9 18:20:53 2024

@author: ralmanza
"""

#       Sydsaeter(2016), Example 15.6.1//pag. 602

from sympy import *


#   Matriz de coeficientes
A=Matrix([[0,2,-1],[1,1,3],[-3,2,2]]);A
#   Vector b
b=Matrix([-7,2,-10]);b
#   Matriz aumentada
Ab=A.row_join(b);Ab
#   Reduccion
Ab.rref()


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
#  0x + 2y -  z = -7
#   x +  y + 3z =  2
# -3x + 2y + 2z = -10

# Define las coordenadas // region de grafica
x = np.linspace(-5, 5, 400)
y = np.linspace(-5, 5, 400)
X, Y = np.meshgrid(x, y)

# Define the three planes
Z1 = (7   + 2*Y) 
Z2 = (2   -   X - Y)/3
Z3 = (-10 + 3*X -2*Y)/2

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
ax.set_ylim([-5, 5])
ax.set_zlim([0, 5])


plt.show()







#