# exercise_loops_conditions.py

values = [3, -1, 4, -2, 5, 11, -8, 3, 4, 6]

neg_count = 0
for v in values:
    if v > 10:
        break
    elif v < 0:
        neg_count += 1 #neg_count = neg_count + 1 
    
print(f'There are {neg_count} negative numbers in this list before the first occurrence of 10 or greater')