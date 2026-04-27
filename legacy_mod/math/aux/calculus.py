'''
Calculus module

Capabilities:
- Derivatives
- Integrals
- to be added...

Courtesy of sympy.py

Script author: A1batr0z
'''

import sympy
x,y,z = sympy.symbols('x y z')

def derivative(function, times = 1):
    return sympy.diff(function, x, times)

def integral(function, upper = 'none', lower = 'none'):
    if(upper != 'none' or lower != 'none'):
        return sympy.integrate(function, x)
    else:
        if(upper == 'none'):
            upper = 0
        elif(lower == 'none'):
            lower = 0
        return sympy.integrate(function, (x, upper, lower))