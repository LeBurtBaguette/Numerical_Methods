# demo_recursion.py

def mystery(a:int,b:int) -> int:
    if b < 1:
        print('negative values are not allowed')
        return 0
    if b == 1:
        return a
    else:
        return a + mystery(a,b-1)
    
result = mystery(4,-6)

print(result)