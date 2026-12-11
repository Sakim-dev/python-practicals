numbers = [10, 20, 30, 40, 50]

# 1. Add 60 at the end
numbers.append(60)
print("After append:", numbers)            # [10, 20, 30, 40, 50, 60]

# 2. Add 5 at the beginning
numbers.insert(0, 5)
print("After insert at 0:", numbers)       # [5, 10, 20, 30, 40, 50, 60]

# 3. Insert 25 between 20 and 30
#    20 is at index 2 now, so insert at index 3
numbers.insert(3, 25)
print("After inserting 25:", numbers)      # [5, 10, 20, 25, 30, 40, 50, 60]

# 4. Delete 40 by value
numbers.remove(40)
print("After remove(40):", numbers)        # [5, 10, 20, 25, 30, 50, 60]

# 5. Delete the first element
del numbers[0]                             # or numbers.pop(0)
print("After deleting first:", numbers)    # [10, 20, 25, 30, 50, 60]