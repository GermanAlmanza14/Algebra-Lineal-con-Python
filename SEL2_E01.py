#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Aug  9 13:02:48 2024

@author: ralmanza
"""

# Asegurate de tener instalada la paqueteria "sympy" con el comando
#       "pip install sympy"

from sympy import *


#   1. la forma simple de resolver el SEL
#   ----------------------------------------

#   Definimos el SEL como 'vectores renglon' -Ejemplo de clase
SEL= Matrix([[3, 2, 5],[7, -2, 3]])
SEL

#   Este comando '.rref()' realiza la Eliminacion Gaussiana
SEL.rref()

#   si solo quieres que aparezca la solucion, hagamos lo siguiente
#   observa que el resultado de '.rref()' es:
#   la matriz reducida y el vector que denota las variables
#   nombramos este resultado de sig forma

mSEL,vSEL=SEL.rref()
mSEL
vSEL

sol=mSEL[:, -1];sol

x=sol[0];x
y=sol[1];y


#   2.  SEL matriz aumentada
#   ----------------------------------------

#   Matriz de coeficientes
A=Matrix([[3, 2],[7, -2]]);A
#   Vector b
b=Matrix([5,3]);b
#   Matriz aumentada
Ab=A.row_join(b);Ab
#   Reduccion
Ab.rref()

#   Para la representacion grafica necesitamos la solucion explicita
mAb,vAb=Ab.rref()
sol_Ab=mAb[:, -1];sol_Ab

sol_Ab[0]
sol_Ab[1]







######################################################

import matplotlib.pyplot as plt
import numpy as np

#   1. Gráfica por defaul
#-----------------------------------------------------
# define el intervalo para 'x'
x = np.linspace(0,3,100)
# define las funciones lineales 
y1 = -3/2*x+5/2
y2 = 7/2*x-3/2

plt.plot(x, y1, color='salmon',label="Equation 1")
plt.plot(x, y2, color='y',label="y2")

# Add solution
plt.scatter(sol_Ab[0], sol_Ab[1], marker='x', color='red')
# Annotate solution
plt.annotate('({}, {})'.format(sol_Ab[0], sol_Ab[1]), sol_Ab)

plt.title('SEL 2x2')
plt.legend()

plt.show()










#   2. Gráfica tradicional en math
#-----------------------------------------------------

import numpy as np
from matplotlib import pyplot as plt

ax=plt.gca()
ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
ax.spines['right'].set_color('none')
ax.spines['top'].set_color('none')
ax.xaxis.set_ticks_position('bottom')
ax.yaxis.set_ticks_position('left')

x = np.linspace(0,3,100)
# define las funciones lineales 
y1 = -3/2*x+5/2
y2 = 7/2*x-3/2

ax.plot(x, y1, color='g',label="y1")
ax.plot(x, y2, color='y',label="y2")

# Add solution
plt.scatter(sol_Ab[0], sol_Ab[1], marker='x', color='red')
# Annotate solution
plt.annotate('({}, {})'.format(sol_Ab[0], sol_Ab[1]), sol_Ab)

ax.set_xlim(0,2)
ax.set_ylim(-2,2.5)

plt.title('SEL 2x2')
plt.legend()

#plt.savefig('SEL2x2.jpg')
plt.savefig('SEL2x2a.jpg', bbox_inches="tight", pad_inches=0)
plt.show()

#



