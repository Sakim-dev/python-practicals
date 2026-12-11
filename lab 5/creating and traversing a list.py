# ============================================================
# STUDENT MARKS ANALYSER
# ============================================================

# 1. Store the marks in a list (ordered, mutable, duplicates allowed)
marks = [67, 45, 82, 71, 56, 90, 38]


# ---------- Display all marks ----------
def display_marks():
    print("All marks:")
    for i, mark in enumerate(marks, start=1):
        print(f"  Student {i}: {mark}")


# ---------- Calculate the average ----------
def average():
    if not marks:                          # guard against empty list
        return 0.0
    return sum(marks) / len(marks)         # total ÷ count


# ---------- Highest mark ----------
def highest():
    if not marks:
        return None
    return max(marks)


# ---------- Lowest mark ----------
def lowest():
    if not marks:
        return None
    return min(marks)


# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    display_marks()

    print(f"\nAverage mark: {average():.2f}")
    print(f"Highest mark: {highest()}")
    print(f"Lowest mark:  {lowest()}")