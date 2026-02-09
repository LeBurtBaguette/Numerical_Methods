# exercise_functions.py

# def factorial(n: int) -> int:
#     res = 1
#     for i in range(1,n+1):
#         res *= i
#     return res

# from math import factorial

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

def taylor_exp(x,n):
    sum_exp = 0
    for i in range(n):
        sum_exp += (x**i) / factorial(i)
    return sum_exp
    
result = factorial(5)
print(f'Factorial of 5 equals {result}')
