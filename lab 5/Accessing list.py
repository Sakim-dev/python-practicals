students = ["John", "Mary", "Peter", "Ann", "David"]

# 1. Display the first student
print("First student:", students[0])

# 2. Display the last student
print("Last student:", students[-1])      # or students[len(students) - 1]

# 3. Display the third student
print("Third student:", students[2])

# 4. Display students from position 2 to 4 (inclusive)
print("Positions 2 to 4:", students[1:4])   # slicing: start=1, stop=4 (exclusive)

# 5. Display the list in reverse order
print("Reverse order:", students[::-1])    # step = -1