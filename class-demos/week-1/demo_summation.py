# demo_summation.py

N = 10_000_000
big = 1.0e8
tiny = 1.0e-8

s1 = big
for _ in range(N):
    s1 += tiny
    

s2 = 0
for _ in range(N):
    s2 += tiny
    
s2 += big

print(s1,s2)