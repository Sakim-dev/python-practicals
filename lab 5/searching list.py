def search_student(students, name):
    """Return index of `name` in `students`, or -1 if not found."""
    for i, student in enumerate(students):
        if student == name:
            return i
    return -1


students = ["John", "Mary", "Peter", "Ann", "David"]
print(search_student(students, "Peter"))   # 2
print(search_student(students, "Zoe"))     # -1