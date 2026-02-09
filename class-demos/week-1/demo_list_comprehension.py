# demo_list_comprehension.py


L = [x**2 for x in range(15) if x % 2 == 0]
print(L)

L2 = []
for i in range(15):
    if i % 2 == 0:
        L2.append(i**2)
        
print(L2)