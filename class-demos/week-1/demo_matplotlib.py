# demo_matplotlib.py

import matplotlib.pyplot as plt
import numpy as np

x = np.arange(0,4,1)
y = np.arange(0,3,1)

my_X_array,Y = np.meshgrid(x,y)
print(my_X_array)
print(Y)

f = my_X_array**2 + Y/3
print(f)

def compute_largest_number(a,b):
    """Compares the numbers a and b, returns the largest number
    Arguments:
    a: parameter 1
    b: parameter 2
    """
    return a if a>b else b


if a > b 
    print("wrong")