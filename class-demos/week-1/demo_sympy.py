# demo_sympy.py

from sympy import symbols, simplify,tan

x = symbols('x')
f = (x-1) * (x + 1) * (x**2 + 1) + 1
f_simplified = simplify(f)
print(f_simplified)


from sympy.abc import a

expr = 2*tan(a)/(1+tan(a)**2)
print(simplify(expr))