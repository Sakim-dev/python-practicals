s=students = {
    "CS001":{"Programming", "Database", "Algorithm"},
    "CS002":{"Programming", "Networking", },
    "CS003":{"Database",  "Algorithm"},
    }

courses = set()


def add_course(course):
    """Add a course to the university catalogue."""
    courses.add(course)                 
    return f"Course '{course}' added to catalogue"


def add_student(reg):
    """Register a new student (no courses yet)."""
    if reg in students:                 
        return "Error: Student already exists"
    students[reg] = set()                
    return f"Student {reg} enrolled"


def register(reg, course):
    if reg not in students:
        return "Error: Student not found"
    if course not in courses:
        return "Error: Course not offered"
    if course in students[reg]:          
        return f"{reg} is already registered for {course}"
    students[reg].add(course)            
    return f"{reg} registered for {course}"



def student_courses(reg):
    if reg not in students:
        print("Student not found")
        return
    if not students[reg]:
        print(f"{reg} has no courses.")
        return
    print(f"\nCourses for {reg}:")
    for c in sorted(students[reg]):      
        print(f"  - {c}")



def course_students(course):
    result = {reg for reg, crs in students.items() if course in crs}
    if not result:
        print(f"No students registered for {course}")
        return
    print(f"\nStudents in {course}:")
    for reg in sorted(result):
        print(f"  - {reg}")



def course_counts():
    counts = {}
    for crs in students.values():
        for c in crs:
            counts[c] = counts.get(c, 0) + 1
    print("\nEnrolment per course:")
    for c, n in sorted(counts.items()):
        print(f"  {c}: {n} student(s)")
    return counts



def drop(reg, course):
    if reg not in students:
        return "Error: Student not found"
    if course not in students[reg]:
        return f"{reg} is not registered for {course}"
    students[reg].discard(course)        # safe remove
    return f"{reg} dropped {course}"

 
def shared_courses(s1, s2):
    if s1 not in students or s2 not in students:
        print("One or both students not found")
        return set()
    common = students[s1] & students[s2]  # set intersection
    if not common:
        print(f"{s1} and {s2} share no courses.")
    else:
        print(f"\nShared courses between {s1} and {s2}:")
        for c in sorted(common):
            print(f"  - {c}")
    return common



def menu():
  
    for c in ["Programming", "Database", "Algorithms", "Networking"]:
        courses.add(c)

    while True:
        print("\n=== Course Registration System ===")
        print("1. Add course        2. Add student")
        print("3. Register course   4. Drop course")
        print("5. Student courses   6. Students in course")
        print("7. Course counts     8. Shared courses")
        print("0. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            print(add_course(input("Course name: ").strip()))

        elif choice == "2":
            print(add_student(input("Reg no: ").strip()))

        elif choice == "3":
            reg = input("Reg no: ").strip()
            crs = input("Course: ").strip()
            print(register(reg, crs))

        elif choice == "4":
            reg = input("Reg no: ").strip()
            crs = input("Course: ").strip()
            print(drop(reg, crs))

        elif choice == "5":
            student_courses(input("Reg no: ").strip())

        elif choice == "6":
            course_students(input("Course: ").strip())

        elif choice == "7":
            course_counts()

        elif choice == "8":
            s1 = input("First reg no: ").strip()
            s2 = input("Second reg no: ").strip()
            shared_courses(s1, s2)

        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()