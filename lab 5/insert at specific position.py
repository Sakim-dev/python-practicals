def insert_at_position(lst, position, value):
    """Insert `value` at `position`. Return True if successful, False if invalid."""
    # Valid positions: 0..len(lst) inclusive (inserting at len(lst) = append)
    if position < 0 or position > len(lst):
        return False
    lst.insert(position, value)
    return True


data = [10, 20, 30]
print(insert_at_position(data, 1, 15))   # True
print(data)                              # [10, 15, 20, 30]

print(insert_at_position(data, 10, 99))  # False (10 > len(data)=4)
print(data)                              # unchanged