#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Aug  9 13:02:48 2024

@author: ralmanza
"""

from sympy import *


######################################################
#   SEL sin solucion
######################################################

#   Matriz de coeficientes
A1=Matrix([[3, 2],[21, 14]]);A1
#   Vector b
b1=Matrix([5,3]);b1
#   Matriz aumentada
Ab1=A1.row_join(b1);Ab1
#   Reduccion
Ab1.rref()

#   Para la representacion grafica necesitamos la solucion explicita
rAb1,vAb1=Ab1.rref()
sAb1=rAb1[:, -1];sAb1



######################################################

import numpy as np
from matplotlib import pyplot as plt

ax=plt.gca()
ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
ax.spines['right'].set_color('none')
ax.spines['top'].set_color('none')
ax.xaxis.set_ticks_position('bottom')
ax.yaxis.set_ticks_position('left')

x = np.linspace(0,10,100)
# define las funciones lineales 
y1 = -3/2*x+5/2
y2 = -3/2*x+3/2

plt.plot(x, y1, color='g',label="y1")
plt.plot(x, y2, color='y',label="y2")

# Add solution
plt.scatter(sAb1[0], sAb1[1], marker='x', color='red')
# Annotate solution
plt.annotate('({}, {})'.format(sAb1[0], sAb1[1]), sAb1)

plt.title('SEL 2x2 sin solucion')
plt.legend()

plt.savefig('SEL2x2_E01b.jpg', bbox_inches="tight", pad_inches=0)
plt.show()





######################################################
#       SEL infinitas soluciones
######################################################



from sympy import *

#   SEL sin solucion
#   Matriz de coeficientes
A1=Matrix([[3, 2],[6, 4]]);A1
#   Vector b
b1=Matrix([5,10]);b1
#   Matriz aumentada
Ab1=A1.row_join(b1);Ab1
#   Reduccion
Ab1.rref()

#   Para la representacion grafica necesitamos la solucion explicita
rAb1,vAb1=Ab1.rref()
sAb1=rAb1[:, -1];sAb1



######################################################


import numpy as np
from matplotlib import pyplot as plt

ax=plt.gca()
ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
ax.spines['right'].set_color('none')
ax.spines['top'].set_color('none')
ax.xaxis.set_ticks_position('bottom')
ax.yaxis.set_ticks_position('left')

x = np.linspace(0,10,100)
# define las funciones lineales 
y1 = -3/2*x+5/2

plt.plot(x, y1, color='g',label="y1")

# Add solution
plt.scatter(sAb1[0], sAb1[1], marker='x', color='red')
# Annotate solution
plt.annotate('({}, {})'.format(sAb1[0], sAb1[1]), sAb1)

plt.title('SEL 2x2 sin solucion')
plt.legend()

plt.savefig('SEL2x2_E01c.jpg', bbox_inches="tight", pad_inches=0)
plt.show()










#
from fractions import Fraction

Fraction(3,1)-Fraction(35,3)
