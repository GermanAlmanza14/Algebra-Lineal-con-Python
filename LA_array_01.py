"""
Created on Mon Aug 15 11:06:48 2022

@author: germanalmanza
"""


# Instalar numpy
#    pip install numpy

# como lo mostre en clase
import matplotlib.pyplot as plt
import numpy as np
import scipy.linalg as la

A = np.array([[3,2],[7,-2]])
b = np.array([5,3])
X = la.solve(A,b)
X


#   Inversa de la matriz
Ai=la.inv(A)
Ai


# Esto lo hice preguntandole a ChatGPT :-)

import sympy as sy
# Define your matrix with rational numbers
A2= sy.Matrix([[3,2],[7,-2]])

# Compute the inverse
A2p=A2.inv();A2p

Xb2=A2p@b;Xb2


# Sol del SEL por producto A1@b
Xb=Ai@b
Xb

4/5

Ai@A

#####    SOLUCION GRAFICA - PLANO-xy
# grafica
plt.figure()

# Set x-axis range
plt.xlim((-1,1))
# Set y-axis range
plt.ylim((-1,1))
# Draw lines to split quadrants
plt.plot([-1, 1], [0, 0], color='C0')
plt.plot([0, 0], [-1, 1], color='C0')


# grafica de linea 5X+3Y=2
x = np.linspace(-1, 1)
y1 = -5/3*x+2/3
plt.plot(x, y1, color='C2')

# grafica de linea 4X-2Y=1
y2 = 2*x-1/2
plt.plot(x, y2, color='C2')

# Add solution
plt.scatter(X[0], X[1], marker='x', color='black')
# Annotate solution
plt.annotate('({:0.3f}, {:0.3f})'.format(X[0], X[1]), X+0.5)

plt.title('SEL CLASE')

plt.show()

#################################################
#    Ejemplo 3x3
#################################################

Ac = np.array([[3, -5,-2],[-1,2,-4],[2,0,1]])
Ac
#   Matriz de resultados
bc = np.array([-22,-15,7])
#   Resolver el sistema de ecuaciones
xc = la.solve(Ac, bc)
xc

#   Inversa de la matriz
Aci=la.inv(Ac)
Aci

Xcp=Aci@bc
Xcp


#   Matriz de coeficientes
A = np.array([[1, 2,0],[2,3,-2],[-1,0,6]])
A
#   Matriz de resultados
b = np.array([-3,-10,9])
#   Resolver el sistema de ecuaciones
x = la.solve(A, b)
x
#   Verificar Solucion
A@x
b

#   Muestra lo que le pides...
print(A)
A
print(x)

#################################################
#    Ejemplo 3x3   Matriz escalonada -modo MATRIX
#################################################
from sympy import * 

A3= Matrix([[3,-5,-2,-22],[-1,2,-4,-15],[2,0,1,7]])
A3
A3.rref()




#   tipo de arreglo/matriz/vector (array)
A.shape

#   Muestra la columna n-1 // inicia en 0,1,...
col1=A[:,0]
col1

col2=A[:,1]
col2

col1.shape

#   definir vector
vector=np.array([2,7,5]).reshape(3,1)
vector
vector.shape

#   Inversa de la matriz
Ai=la.inv(A)
Ai
#   Resolver el sistema de equaciones
Ai@b


#   Determinante
DetA=la.det(A)
DetA

Ac=np.array([[1, 3,1],[2,1,3],[-1,2,1]])
DetAc=la.det(Ac)
DetAc

#   Matriz identidad

# con numpy
I3n=np.identity(3)
I3n

I3=np.eye(3)
I3

2*I3
A

#   Operaciones de matrices
B=5*I3-2*A
B

#   Definimos otra matriz
B1 = np.array([[5,2,0],[0,1,2],[1,1,1]])

#   El prod de matrices es no conmutativo
C1=B1@A
C2=A@B1
C1
C2
C1==C2


mA=np.array([[1,2],[-1,1]])
mAi=la.inv(mA)
mAi

mA@mAi

mB=np.array([[1,0],[2,-1]])

mA@mB
mB@mA

mA3=mA@mA@mA
mA3


from numpy.linalg import matrix_power as mpow
#   Potencia de una matriz
mpow(mA,3)









#





