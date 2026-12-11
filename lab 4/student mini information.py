
students = {}       

courses = {}       

course_order = []  

CURRENT_SEMESTER = (2026, 1)



def add_student(reg, name, programme, year):
    if reg in students:                                  
        return f"Error: Student {reg} already exists"
    if not (1 <= year <= 6):
        return "Error: Year must be 1–6"
    students[reg] = {
        "name": name,
        "programme": programme,
        "year": year,
        "courses": set(),                              
        "marks": {}                                      
    }
    return f"Student '{name}' ({reg}) added"


def delete_student(reg):
    if reg not in students:
        return f"Error: Student {reg} not found"
    removed = students.pop(reg)
    return f"Deleted student '{removed['name']}' ({reg})"


def search_student(reg):
    if reg not in students:
        print(f"No student with registration number {reg}")
        return None
    s = students[reg]
    print(f"\nRegistration: {reg}")
    print(f"Name:         {s['name']}")
    print(f"Programme:    {s['programme']}")
    print(f"Year:         {s['year']}")
    print(f"Courses:      {', '.join(sorted(s['courses'])) or '(none)'}")
    print(f"Marks:        {', '.join(f'{c}:{m}' for c, m in s['marks'].items()) or '(none)'}")
    return s


def update_student(reg, field, value):
    if reg not in students:
        return f"Error: Student {reg} not found"
    if field not in {"name", "programme", "year"}:
        return "Error: Can only update name, programme, or year"
    if field == "year" and not (1 <= value <= 6):
        return "Error: Year must be 1–6"
    students[reg][field] = value
    return f"Updated {field} for {reg}"


def display_students():
    if not students:
        print("No students registered.")
        return
    print(f"\n{'Reg':<8} {'Name':<18} {'Programme':<22} {'Year':>4} {'Avg':>6}")
    print("-" * 65)
    for reg in sorted(students):
        s = students[reg]
        avg = student_average(reg)
        print(f"{reg:<8} {s['name']:<18} {s['programme']:<22} "
              f"{s['year']:>4} {avg:>6.1f}")



def add_course(course_name, credit_hours, semester):
    """semester is a tuple: (year, semester_number)."""
    if course_name in courses:
        return f"Error: Course '{course_name}' already exists"
    courses[course_name] = {
        "credit_hours": credit_hours,
        "semester": semester                             
    }
    course_order.append(course_name)                    
    return f"Course '{course_name}' added ({credit_hours} credits, semester {semester})"


def register_student_in_course(reg, course):
    if reg not in students:
        return f"Error: Student {reg} not found"
    if course not in courses:
        return f"Error: Course '{course}' not offered"
    if course in students[reg]["courses"]:              
        return f"{reg} already registered for {course}"
    students[reg]["courses"].add(course)                
    return f"{reg} registered for {course}"


def drop_course(reg, course):
    if reg not in students:
        return f"Error: Student {reg} not found"
    if course not in students[reg]["courses"]:
        return f"{reg} is not registered for {course}"
    students[reg]["courses"].discard(course)            
    students[reg]["marks"].pop(course, None)           
    return f"{reg} dropped {course}"


def display_courses():
    if not courses:
        print("No courses offered.")
        return
    print("\nCourses offered:")
    print(f"{'Course':<18} {'Credits':>7} {'Semester'}")
    print("-" * 50)
    for c in course_order:                              
        info = courses[c]
        sem = info["semester"]
        print(f"{c:<18} {info['credit_hours']:>7} (sem {sem[1]}, {sem[0]})")


def display_student_courses(reg):
    if reg not in students:
        print(f"Student {reg} not found")
        return
    crs = students[reg]["courses"]
    if not crs:
        print(f"{reg} has no courses.")
        return
    print(f"\nCourses for {reg}:")
    for c in sorted(crs):
        info = courses.get(c, {})
        credits = info.get("credit_hours", "?")
        print(f"  {c} ({credits} credits)")




def enter_marks(reg, course, mark):
    if reg not in students:
        return f"Error: Student {reg} not found"
    if course not in students[reg]["courses"]:
        return f"Error: {reg} is not registered for {course}"
    if not (0 <= mark <= 100):
        return "Error: Mark must be 0–100"
    students[reg]["marks"][course] = mark
    return f"Mark {mark} recorded for {reg} in {course}"


def student_average(reg):
    marks = students[reg]["marks"]
    if not marks:
        return 0.0
    return sum(marks.values()) / len(marks)


def determine_grade(mark):
    if mark >= 70: return "A"
    elif mark >= 60: return "B"
    elif mark >= 50: return "C"
    elif mark >= 40: return "D"
    else: return "E"


def highest_performing_student():
    if not students:
        return None
    best_reg = max(students, key=student_average)
    return best_reg, student_average(best_reg)


def lowest_performing_student():
    if not students:
        return None
    worst_reg = min(students, key=student_average)
    return worst_reg, student_average(worst_reg)



def num_students():
    return len(students)


def students_per_course():
    counts = {}
    for s in students.values():
        for c in s["courses"]:                           
            counts[c] = counts.get(c, 0) + 1
    return counts


def overall_average_mark():
    all_marks = [m for s in students.values() for m in s["marks"].values()]
    return sum(all_marks) / len(all_marks) if all_marks else 0.0


def overall_highest_mark():
    all_marks = [m for s in students.values() for m in s["marks"].values()]
    return max(all_marks) if all_marks else None


def overall_lowest_mark():
    all_marks = [m for s in students.values() for m in s["marks"].values()]
    return min(all_marks) if all_marks else None


def unique_course_count():
    """Union of all courses students are registered for."""
    all_courses = set()
    for s in students.values():
        all_courses |= s["courses"]                       
    return len(all_courses)




def menu():
    add_course("DSA", 3, CURRENT_SEMESTER)
    add_course("Database", 3, CURRENT_SEMESTER)
    add_course("Networking", 3, CURRENT_SEMESTER)
    add_student("CS001", "John", "Computer Science", 3)
    add_student("CS002", "Mary", "Computer Science", 2)
    add_student("CS003", "Peter", "IT", 1)
    register_student_in_course("CS001", "DSA")
    register_student_in_course("CS001", "Database")
    register_student_in_course("CS001", "Networking")
    register_student_in_course("CS002", "DSA")
    register_student_in_course("CS003", "Database")
    enter_marks("CS001", "DSA", 75)
    enter_marks("CS001", "Database", 68)
    enter_marks("CS001", "Networking", 82)
    enter_marks("CS002", "DSA", 55)
    enter_marks("CS003", "Database", 90)

    while True:
        print("\n=== Mini Student Information System ===")
        print("--- Student ---")
        print("1. Add student      2. Delete student")
        print("3. Search student   4. Update student")
        print("5. Display students")
        print("--- Course ---")
        print("6. Add course       7. Register for course")
        print("8. Drop course      9. Display courses")
        print("--- Academic ---")
        print("10. Enter marks     11. Average")
        print("12. Grade           13. Highest performer")
        print("14. Lowest performer")
        print("--- Statistics ---")
        print("15. Report          0. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            reg = input("Reg no: ").strip()
            name = input("Name: ").strip()
            prog = input("Programme: ").strip()
            yr = int(input("Year: "))
            print(add_student(reg, name, prog, yr))

        elif choice == "2":
            print(delete_student(input("Reg no: ").strip()))

        elif choice == "3":
            search_student(input("Reg no: ").strip())

        elif choice == "4":
            reg = input("Reg no: ").strip()
            field = input("Field (name/programme/year): ").strip()
            raw = input(f"New {field}: ").strip()
            value = int(raw) if field == "year" else raw
            print(update_student(reg, field, value))

        elif choice == "5":
            display_students()

        elif choice == "6":
            c = input("Course name: ").strip()
            credits = int(input("Credit hours: "))
            yr = int(input("Semester year: "))
            sem = int(input("Semester number (1/2): "))
            print(add_course(c, credits, (yr, sem)))

        elif choice == "7":
            reg = input("Reg no: ").strip()
            c = input("Course: ").strip()
            print(register_student_in_course(reg, c))

        elif choice == "8":
            reg = input("Reg no: ").strip()
            c = input("Course: ").strip()
            print(drop_course(reg, c))

        elif choice == "9":
            display_courses()

        elif choice == "10":
            reg = input("Reg no: ").strip()
            c = input("Course: ").strip()
            m = float(input("Mark: "))
            print(enter_marks(reg, c, m))

        elif choice == "11":
            reg = input("Reg no: ").strip()
            if reg in students:
                print(f"Average: {student_average(reg):.1f}")
            else:
                print("Student not found")

        elif choice == "12":
            m = float(input("Mark: "))
            print(f"Grade: {determine_grade(m)}")

        elif choice == "13":
            result = highest_performing_student()
            if result:
                reg, avg = result
                print(f"Top student: {students[reg]['name']} ({reg}) avg {avg:.1f}")

        elif choice == "14":
            result = lowest_performing_student()
            if result:
                reg, avg = result
                print(f"Lowest: {students[reg]['name']} ({reg}) avg {avg:.1f}")

        elif choice == "15":
            print(f"\nNumber of students:      {num_students()}")
            print(f"Unique courses:          {unique_course_count()}")
            print(f"Overall average mark:    {overall_average_mark():.1f}")
            print(f"Highest mark:            {overall_highest_mark()}")
            print(f"Lowest mark:             {overall_lowest_mark()}")
            print("\nStudents per course:")
            for c, n in sorted(students_per_course().items()):
                print(f"  {c}: {n} student(s)")

        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()